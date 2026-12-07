"""Windows receiver for remotely supplied native WMX3 C++ programs.

The wire format matches the existing C# receiver (an 8-byte big-endian JSON
length followed by UTF-8 JSON), but the request type is ``wmx3_cpp_code`` and a
single ``code`` value is written as ``Program.cpp``.

The receiver intentionally runs requests one at a time because WMX3 programs
usually control one shared engine or motion system.
"""

from __future__ import annotations

import argparse
import base64
import ctypes
from ctypes import wintypes
from contextlib import nullcontext
import glob
import hashlib
import hmac
import json
import locale
import os
from pathlib import Path
import re
import shutil
import socket
import struct
import subprocess
import threading
import time
from typing import Any, BinaryIO
import uuid


DEFAULT_HOST = "0.0.0.0"
DEFAULT_PORT = 7788
DEFAULT_WMX3_ROOT = r"C:\Program Files\SoftServo\WMX3"
DEFAULT_RUN_ROOT = Path(__file__).resolve().parent / "wmx3_cpp_remote_runs"
DEFAULT_COLLECT_GLOBS = [
    "*.csv",
    "*.log",
    "*.txt",
    "logs/*",
    "Logs/*",
    "bin/x64/Release/*.csv",
    "bin/x64/Release/*.log",
    "bin/x64/Release/*.txt",
    "bin/x86/Release/*.csv",
    "bin/x86/Release/*.log",
    "bin/x86/Release/*.txt",
]
MAX_PACKET_BYTES = 64 * 1024 * 1024
MAX_ARTIFACT_BYTES = 8 * 1024 * 1024
MAX_PROCESS_OUTPUT_BYTES = 8 * 1024 * 1024
DEFAULT_RECEIVE_TIMEOUT = 30.0
DEFAULT_SEND_TIMEOUT = 30.0
PROCESS_CLEANUP_TIMEOUT = 10.0
JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE = 0x00002000
JOB_OBJECT_EXTENDED_LIMIT_INFORMATION = 9
TEXT_ARTIFACT_SUFFIXES = {
    ".csv",
    ".ini",
    ".json",
    ".log",
    ".md",
    ".txt",
    ".xml",
}

# WMX3 User Manual 3.6u1, Tutorial 1-1. IMDll.lib and WMX3Api.lib are
# mandatory; the other WMX3 module libraries are harmless when unused and
# allow a received program to use any of the modules covered by the tutorial.
WMX3_LIBRARIES = [
    "AdvancedMotionApi.lib",
    "ApiBufferApi.lib",
    "CompensationApi.lib",
    "CoreMotionApi.lib",
    "CyclicBufferApi.lib",
    "EventApi.lib",
    "IMDll.lib",
    "IOApi.lib",
    "LogApi.lib",
    "UserMemoryApi.lib",
    "WMX3Api.lib",
]
REQUIRED_WMX3_LIBRARIES = {"imdll.lib", "wmx3api.lib"}
MSVC_COMPATIBILITY_LIBRARIES = [
    "legacy_stdio_definitions.lib",
    "legacy_stdio_wide_specifiers.lib",
]
SAFE_LIBRARY_NAME = re.compile(r"^[A-Za-z0-9_.+\-]+\.lib$", re.IGNORECASE)
SAFE_PROJECT_NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,63}$")

ENGINE_TIMER_POLICY_VERSION = 1
PROCESS_POWER_THROTTLING = 4
IGNORE_TIMER_RESOLUTION = 0x4


class PowerThrottlingState(ctypes.Structure):
    _fields_ = [
        ("version", ctypes.c_uint32),
        ("control", ctypes.c_uint32),
        ("state", ctypes.c_uint32),
    ]


def honor_engine_timer_request(kernel32: Any, process: Any) -> dict[str, Any]:
    """Keep the engine's own timer request honored, preserving other policy bits."""
    original = PowerThrottlingState(1, 0, 0)
    if not kernel32.GetProcessInformation(
        process, PROCESS_POWER_THROTTLING,
        ctypes.byref(original), ctypes.sizeof(original),
    ):
        raise ctypes.WinError(ctypes.get_last_error())
    changed = not (
        original.control & IGNORE_TIMER_RESOLUTION
        and not original.state & IGNORE_TIMER_RESOLUTION
    )
    if changed:
        desired = PowerThrottlingState(
            1, original.control | IGNORE_TIMER_RESOLUTION,
            original.state & ~IGNORE_TIMER_RESOLUTION,
        )
        if not kernel32.SetProcessInformation(
            process, PROCESS_POWER_THROTTLING,
            ctypes.byref(desired), ctypes.sizeof(desired),
        ):
            raise ctypes.WinError(ctypes.get_last_error())
    observed = PowerThrottlingState(1, 0, 0)
    if not kernel32.GetProcessInformation(
        process, PROCESS_POWER_THROTTLING,
        ctypes.byref(observed), ctypes.sizeof(observed),
    ):
        raise ctypes.WinError(ctypes.get_last_error())
    if not observed.control & IGNORE_TIMER_RESOLUTION or observed.state & IGNORE_TIMER_RESOLUTION:
        raise RuntimeError("WMX3Engine timer resolution policy did not take effect.")
    return {
        "changed": changed,
        "control_mask": observed.control,
        "state_mask": observed.state,
        "timer_request_honored": True,
    }


def apply_engine_timer_policy(wmx3_root: Path) -> list[dict[str, Any]]:
    """Apply only to WMX3Engine.exe belonging to the configured installation."""
    if os.name != "nt":
        raise RuntimeError("WMX3 engine timer policy requires Windows.")

    class ProcessEntry(ctypes.Structure):
        _fields_ = [
            ("size", wintypes.DWORD), ("usage", wintypes.DWORD),
            ("pid", wintypes.DWORD), ("heap", ctypes.c_size_t),
            ("module", wintypes.DWORD), ("threads", wintypes.DWORD),
            ("parent_pid", wintypes.DWORD), ("priority", wintypes.LONG),
            ("flags", wintypes.DWORD), ("exe", wintypes.WCHAR * 260),
        ]

    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateToolhelp32Snapshot.argtypes = (wintypes.DWORD, wintypes.DWORD)
    k.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
    for name in ("Process32FirstW", "Process32NextW"):
        function = getattr(k, name)
        function.argtypes = (wintypes.HANDLE, ctypes.POINTER(ProcessEntry))
        function.restype = wintypes.BOOL
    k.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
    k.OpenProcess.restype = wintypes.HANDLE
    k.QueryFullProcessImageNameW.argtypes = (
        wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR,
        ctypes.POINTER(wintypes.DWORD),
    )
    k.QueryFullProcessImageNameW.restype = wintypes.BOOL
    for name in ("GetProcessInformation", "SetProcessInformation"):
        function = getattr(k, name)
        function.argtypes = (
            wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD,
        )
        function.restype = wintypes.BOOL
    k.CloseHandle.argtypes = (wintypes.HANDLE,)
    k.CloseHandle.restype = wintypes.BOOL
    snapshot = k.CreateToolhelp32Snapshot(0x2, 0)
    if snapshot == ctypes.c_void_p(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    expected = os.path.normcase(os.path.abspath(wmx3_root / "WMX3Engine.exe"))
    processes = []
    try:
        entry = ProcessEntry()
        entry.size = ctypes.sizeof(entry)
        found = k.Process32FirstW(snapshot, ctypes.byref(entry))
        if not found and ctypes.get_last_error() != 18:  # ERROR_NO_MORE_FILES
            raise ctypes.WinError(ctypes.get_last_error())
        while found:
            if entry.exe.casefold() == "wmx3engine.exe":
                process = k.OpenProcess(0x1000 | 0x200, False, entry.pid)
                if not process:
                    if ctypes.get_last_error() == 87:  # exited during enumeration
                        found = k.Process32NextW(snapshot, ctypes.byref(entry))
                        continue
                    raise ctypes.WinError(ctypes.get_last_error())
                try:
                    path = ctypes.create_unicode_buffer(32768)
                    size = wintypes.DWORD(len(path))
                    if not k.QueryFullProcessImageNameW(process, 0, path, ctypes.byref(size)):
                        raise ctypes.WinError(ctypes.get_last_error())
                    if os.path.normcase(os.path.abspath(path.value)) == expected:
                        result = honor_engine_timer_request(k, process)
                        processes.append({"pid": entry.pid, "executable": path.value, **result})
                finally:
                    k.CloseHandle(process)
            found = k.Process32NextW(snapshot, ctypes.byref(entry))
        if ctypes.get_last_error() != 18:
            raise ctypes.WinError(ctypes.get_last_error())
    finally:
        k.CloseHandle(snapshot)
    return processes


class EngineTimerPolicyMonitor:
    """Recheck policies and new engine PIDs while the receiver is alive."""

    def __init__(self, root: Path, *, apply=None, interval: float = 0.2):
        self.root = root
        self.apply = apply or apply_engine_timer_policy
        self.interval = interval
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._thread = None
        self._last_notice = None

    def refresh(self, *, require_success: bool = False) -> dict[str, Any]:
        with self._lock:
            try:
                processes = self.apply(self.root)
                result = {
                    "version": ENGINE_TIMER_POLICY_VERSION,
                    "status": "applied" if processes else "waiting_for_engine",
                    "processes": processes,
                }
            except Exception as exc:
                result = {
                    "version": ENGINE_TIMER_POLICY_VERSION,
                    "status": "error", "processes": [], "error": str(exc),
                }
                if require_success:
                    raise RuntimeError(f"WMX3 engine timer policy failed: {exc}") from exc
            notice = (result["status"], tuple(p["pid"] for p in result["processes"]), result.get("error"))
            if notice != self._last_notice or any(p.get("changed") for p in result["processes"]):
                print("WMX3 engine timer policy: " + json.dumps(result), flush=True)
                self._last_notice = notice
            return result

    def start(self) -> None:
        self.refresh(require_success=True)
        self._thread = threading.Thread(target=self._watch, name="wmx3-engine-timer", daemon=True)
        self._thread.start()

    def _watch(self) -> None:
        while not self._stop.wait(self.interval):
            self.refresh()

    def stop(self) -> None:
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=2)

    def __enter__(self):
        self.start()
        return self

    def __exit__(self, *exc):
        self.stop()


class ChecksumMismatch(ValueError):
    pass


class PacketSendTimeout(TimeoutError):
    pass


class IoCounters(ctypes.Structure):
    _fields_ = [
        ("read_operation_count", ctypes.c_ulonglong),
        ("write_operation_count", ctypes.c_ulonglong),
        ("other_operation_count", ctypes.c_ulonglong),
        ("read_transfer_count", ctypes.c_ulonglong),
        ("write_transfer_count", ctypes.c_ulonglong),
        ("other_transfer_count", ctypes.c_ulonglong),
    ]


class JobObjectBasicLimitInformation(ctypes.Structure):
    _fields_ = [
        ("per_process_user_time_limit", ctypes.c_longlong),
        ("per_job_user_time_limit", ctypes.c_longlong),
        ("limit_flags", wintypes.DWORD),
        ("minimum_working_set_size", ctypes.c_size_t),
        ("maximum_working_set_size", ctypes.c_size_t),
        ("active_process_limit", wintypes.DWORD),
        ("affinity", ctypes.c_size_t),
        ("priority_class", wintypes.DWORD),
        ("scheduling_class", wintypes.DWORD),
    ]


class JobObjectExtendedLimitInformation(ctypes.Structure):
    _fields_ = [
        ("basic_limit_information", JobObjectBasicLimitInformation),
        ("io_info", IoCounters),
        ("process_memory_limit", ctypes.c_size_t),
        ("job_memory_limit", ctypes.c_size_t),
        ("peak_process_memory_used", ctypes.c_size_t),
        ("peak_job_memory_used", ctypes.c_size_t),
    ]


def send_packet(
    sock: socket.socket,
    payload: dict[str, Any],
    send_timeout: float | None = None,
) -> None:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    previous_timeout = sock.gettimeout()
    try:
        if send_timeout is not None:
            sock.settimeout(send_timeout)
        sock.sendall(struct.pack("!Q", len(data)))
        sock.sendall(data)
    except TimeoutError as exc:
        if send_timeout is None:
            raise
        raise PacketSendTimeout(
            f"Response was not fully sent within {send_timeout:g} seconds."
        ) from exc
    finally:
        sock.settimeout(previous_timeout)


def recv_exact(
    sock: socket.socket, size: int, deadline: float | None = None
) -> bytes:
    chunks: list[bytes] = []
    remaining = size
    while remaining:
        if deadline is not None:
            timeout = deadline - time.monotonic()
            if timeout <= 0:
                raise TimeoutError
            sock.settimeout(timeout)
        chunk = sock.recv(remaining)
        if not chunk:
            raise ConnectionError(
                "Socket closed before enough data was received."
            )
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def recv_packet(
    sock: socket.socket,
    max_packet_bytes: int = MAX_PACKET_BYTES,
    receive_timeout: float = DEFAULT_RECEIVE_TIMEOUT,
) -> dict[str, Any]:
    if not 0 < receive_timeout < float("inf"):
        raise ValueError("receive_timeout must be a positive finite number.")

    deadline = time.monotonic() + receive_timeout
    previous_timeout = sock.gettimeout()
    try:
        size = struct.unpack("!Q", recv_exact(sock, 8, deadline))[0]
        if size > max_packet_bytes:
            raise ValueError(
                f"Request packet is too large: {size} bytes "
                f"(limit: {max_packet_bytes} bytes)."
            )
        data = recv_exact(sock, size, deadline)
        payload = json.loads(data.decode("utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("Request payload must be a JSON object.")
        return payload
    except TimeoutError as exc:
        raise TimeoutError(
            f"Request was not fully received within {receive_timeout:g} "
            "seconds."
        ) from exc
    finally:
        sock.settimeout(previous_timeout)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def unique_encodings(names: list[str]) -> list[str]:
    encodings: list[str] = []
    seen: set[str] = set()
    for name in names:
        if not name:
            continue
        normalized = name.lower().replace("_", "-")
        if normalized in seen:
            continue
        try:
            "".encode(name)
        except LookupError:
            continue
        seen.add(normalized)
        encodings.append(name)
    return encodings


def windows_code_page_encodings() -> list[str]:
    encodings: list[str] = []
    if os.name == "nt":
        try:
            kernel32 = ctypes.windll.kernel32
            encodings.extend(
                [
                    f"cp{kernel32.GetConsoleOutputCP()}",
                    f"cp{kernel32.GetOEMCP()}",
                    f"cp{kernel32.GetACP()}",
                ]
            )
        except Exception:
            pass
    encodings.append(locale.getpreferredencoding(False))
    return encodings


def decode_score(text: str, used_replacement: bool) -> int:
    mojibake_markers = (
        "\u951f",
        "\u8119",
        "\u8117",
        "\u811b",
        "\u811c",
        "\u732b\u9a74",
        "\u93c9",
        "\u5a11",
        "\u95b3",
    )
    replacement_count = text.count("\ufffd")
    control_count = sum(
        1 for ch in text if ord(ch) < 32 and ch not in "\r\n\t"
    )
    marker_count = sum(text.count(marker) for marker in mojibake_markers)
    return (
        replacement_count * 1000
        + control_count * 50
        + marker_count * 10
        + (100 if used_replacement else 0)
    )


def decode_text_bytes(data: bytes) -> tuple[str, str]:
    if not data:
        return "", ""

    candidates = unique_encodings(
        [
            "utf-8-sig",
            "utf-8",
            *windows_code_page_encodings(),
            "gb18030",
            "gbk",
            "cp936",
            "cp1252",
            "latin-1",
        ]
    )

    best_text = data.decode(candidates[-1], errors="replace")
    best_encoding = candidates[-1]
    best_score = decode_score(best_text, True)
    for encoding in candidates:
        try:
            text = data.decode(encoding)
            used_replacement = False
        except UnicodeDecodeError:
            text = data.decode(encoding, errors="replace")
            used_replacement = True
        score = decode_score(text, used_replacement)
        if score < best_score:
            best_text = text
            best_encoding = encoding
            best_score = score
            if score == 0:
                break

    return best_text, best_encoding


def run_process(
    cmd: list[str],
    cwd: Path,
    timeout: float,
    env: dict[str, str],
) -> dict[str, Any]:
    started_at = time.perf_counter()
    try:
        result = subprocess.run(
            cmd,
            cwd=str(cwd),
            capture_output=True,
            timeout=timeout,
            env=env,
        )
        stdout, stdout_encoding = decode_text_bytes(result.stdout or b"")
        stderr, stderr_encoding = decode_text_bytes(result.stderr or b"")
        return {
            "status": "ok" if result.returncode == 0 else "error",
            "returncode": result.returncode,
            "stdout": stdout,
            "stderr": stderr,
            "stdout_encoding": stdout_encoding,
            "stderr_encoding": stderr_encoding,
            "elapsed_seconds": time.perf_counter() - started_at,
        }
    except subprocess.TimeoutExpired as exc:
        stdout_bytes = exc.stdout or b""
        stderr_bytes = exc.stderr or b""
        if not isinstance(stdout_bytes, bytes):
            stdout_bytes = str(stdout_bytes).encode(
                "utf-8", errors="replace"
            )
        if not isinstance(stderr_bytes, bytes):
            stderr_bytes = str(stderr_bytes).encode(
                "utf-8", errors="replace"
            )
        stdout, stdout_encoding = decode_text_bytes(stdout_bytes)
        stderr, stderr_encoding = decode_text_bytes(stderr_bytes)
        return {
            "status": "timeout",
            "returncode": None,
            "stdout": stdout,
            "stderr": stderr
            or f"Process timed out after {timeout} seconds.",
            "stdout_encoding": stdout_encoding,
            "stderr_encoding": stderr_encoding,
            "elapsed_seconds": time.perf_counter() - started_at,
        }


def create_kill_on_close_job() -> int:
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    create_job = kernel32.CreateJobObjectW
    create_job.argtypes = (ctypes.c_void_p, wintypes.LPCWSTR)
    create_job.restype = wintypes.HANDLE
    set_job_information = kernel32.SetInformationJobObject
    set_job_information.argtypes = (
        wintypes.HANDLE,
        ctypes.c_int,
        ctypes.c_void_p,
        wintypes.DWORD,
    )
    set_job_information.restype = wintypes.BOOL

    job_handle = create_job(None, None)
    if not job_handle:
        raise ctypes.WinError(ctypes.get_last_error())

    information = JobObjectExtendedLimitInformation()
    information.basic_limit_information.limit_flags = (
        JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    )
    if not set_job_information(
        job_handle,
        JOB_OBJECT_EXTENDED_LIMIT_INFORMATION,
        ctypes.byref(information),
        ctypes.sizeof(information),
    ):
        error = ctypes.WinError(ctypes.get_last_error())
        close_process_job(int(job_handle))
        raise error
    return int(job_handle)


def assign_process_to_job(job_handle: int, process: subprocess.Popen) -> None:
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    assign_process = kernel32.AssignProcessToJobObject
    assign_process.argtypes = (wintypes.HANDLE, wintypes.HANDLE)
    assign_process.restype = wintypes.BOOL
    if not assign_process(
        wintypes.HANDLE(job_handle),
        wintypes.HANDLE(int(process._handle)),
    ):
        raise ctypes.WinError(ctypes.get_last_error())


def close_process_job(job_handle: int) -> None:
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    close_handle = kernel32.CloseHandle
    close_handle.argtypes = (wintypes.HANDLE,)
    close_handle.restype = wintypes.BOOL
    if not close_handle(wintypes.HANDLE(job_handle)):
        raise ctypes.WinError(ctypes.get_last_error())


def terminate_process_job(job_handle: int, timeout: float) -> bool:
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    terminate_job = kernel32.TerminateJobObject
    terminate_job.argtypes = (wintypes.HANDLE, wintypes.UINT)
    terminate_job.restype = wintypes.BOOL
    wait_for_single_object = kernel32.WaitForSingleObject
    wait_for_single_object.argtypes = (wintypes.HANDLE, wintypes.DWORD)
    wait_for_single_object.restype = wintypes.DWORD

    handle = wintypes.HANDLE(job_handle)
    if not terminate_job(handle, 1):
        raise ctypes.WinError(ctypes.get_last_error())
    wait_result = wait_for_single_object(handle, max(1, int(timeout * 1000)))
    if wait_result == 0xFFFFFFFF:
        raise ctypes.WinError(ctypes.get_last_error())
    return wait_result == 0


def terminate_process_tree(
    process: subprocess.Popen, timeout: float
) -> dict[str, Any]:
    result: dict[str, Any] = {
        "method": "direct_process_kill",
        "process_pid": process.pid,
        "process_exited": process.poll() is not None,
    }
    if process.poll() is None and os.name == "nt":
        try:
            taskkill = subprocess.run(
                [
                    "taskkill.exe",
                    "/PID",
                    str(process.pid),
                    "/T",
                    "/F",
                ],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=timeout,
            )
            result["method"] = "taskkill_process_tree"
            result["taskkill_returncode"] = taskkill.returncode
        except (OSError, subprocess.TimeoutExpired) as exc:
            result["taskkill_error"] = repr(exc)

    if process.poll() is None:
        try:
            process.kill()
        except OSError as exc:
            result["direct_kill_error"] = repr(exc)
    try:
        process.wait(timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        result["wait_error"] = repr(exc)
    result["process_exited"] = process.poll() is not None
    return result


def read_captured_output(
    stream: BinaryIO, max_bytes: int
) -> tuple[bytes, bool]:
    stream.flush()
    size = stream.seek(0, os.SEEK_END)
    stream.seek(0)
    data = stream.read(max_bytes)
    return data, size > len(data)


def run_process_with_file_capture(
    cmd: list[str],
    cwd: Path,
    timeout: float,
    env: dict[str, str],
    max_output_bytes: int = MAX_PROCESS_OUTPUT_BYTES,
    isolate_process_tree: bool = True,
) -> dict[str, Any]:
    started_at = time.perf_counter()
    stdout_path = cwd / ".receiver_stdout.bin"
    stderr_path = cwd / ".receiver_stderr.bin"
    timed_out = False
    isolation_error = ""
    job_handle: int | None = None
    cleanup: dict[str, Any] = {
        "isolation_requested": isolate_process_tree,
        "isolation_active": False,
        "forced": False,
    }

    if isolate_process_tree and os.name == "nt":
        try:
            job_handle = create_kill_on_close_job()
        except OSError as exc:
            isolation_error = repr(exc)

    with stdout_path.open("w+b") as stdout_file, stderr_path.open(
        "w+b"
    ) as stderr_file:
        try:
            process = subprocess.Popen(
                cmd,
                cwd=str(cwd),
                stdout=stdout_file,
                stderr=stderr_file,
                env=env,
            )
        except Exception:
            if job_handle is not None:
                close_process_job(job_handle)
            raise

        if job_handle is not None:
            try:
                assign_process_to_job(job_handle, process)
                cleanup["isolation_active"] = True
            except OSError as exc:
                isolation_error = repr(exc)
                close_process_job(job_handle)
                job_handle = None

        try:
            returncode = process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            returncode = None
            cleanup["forced"] = True

        if job_handle is not None:
            try:
                cleanup["method"] = "windows_job_object"
                cleanup["job_empty"] = terminate_process_job(
                    job_handle, PROCESS_CLEANUP_TIMEOUT
                )
            except OSError as exc:
                cleanup["job_terminate_error"] = repr(exc)
            finally:
                try:
                    close_process_job(job_handle)
                except OSError as exc:
                    cleanup["job_close_error"] = repr(exc)
                job_handle = None

        if (
            timed_out
            and cleanup["isolation_active"]
            and process.poll() is None
        ):
            try:
                process.wait(timeout=PROCESS_CLEANUP_TIMEOUT)
            except subprocess.TimeoutExpired as exc:
                cleanup["job_wait_error"] = repr(exc)

        if timed_out and process.poll() is None:
            cleanup.update(
                terminate_process_tree(process, PROCESS_CLEANUP_TIMEOUT)
            )
        else:
            cleanup["process_pid"] = process.pid
            cleanup["process_exited"] = process.poll() is not None

        if isolation_error:
            cleanup["isolation_error"] = isolation_error
        cleanup["succeeded"] = bool(cleanup["process_exited"]) and (
            not isolate_process_tree
            or (
                cleanup["isolation_active"]
                and cleanup.get("job_empty") is True
            )
        )

        stdout_bytes, stdout_truncated = read_captured_output(
            stdout_file, max_output_bytes
        )
        stderr_bytes, stderr_truncated = read_captured_output(
            stderr_file, max_output_bytes
        )

    stdout, stdout_encoding = decode_text_bytes(stdout_bytes)
    stderr, stderr_encoding = decode_text_bytes(stderr_bytes)
    if stdout_truncated:
        stdout = (
            stdout.rstrip()
            + f"\n[receiver truncated stdout at {max_output_bytes} bytes]"
        )
    if stderr_truncated:
        stderr = (
            stderr.rstrip()
            + f"\n[receiver truncated stderr at {max_output_bytes} bytes]"
        )
    if timed_out:
        stderr = (
            stderr.rstrip()
            + f"\nProcess timed out after {timeout} seconds."
        ).strip()

    return {
        "status": (
            "timeout"
            if timed_out
            else (
                "cleanup_error"
                if not cleanup["succeeded"]
                else ("ok" if returncode == 0 else "error")
            )
        ),
        "returncode": returncode,
        "stdout": stdout,
        "stderr": stderr,
        "stdout_encoding": stdout_encoding,
        "stderr_encoding": stderr_encoding,
        "stdout_truncated": stdout_truncated,
        "stderr_truncated": stderr_truncated,
        "cleanup": cleanup,
        "elapsed_seconds": time.perf_counter() - started_at,
    }


def safe_target(root: Path, relative_path: str) -> Path:
    if not relative_path or "\x00" in relative_path:
        raise ValueError("File path must be a non-empty relative path.")
    normalized = relative_path.replace("\\", "/")
    if re.match(r"^[A-Za-z]:", normalized):
        raise ValueError(f"Absolute paths are not allowed: {relative_path}")

    root_resolved = root.resolve()
    target = (root_resolved / normalized).resolve()
    try:
        target.relative_to(root_resolved)
    except ValueError as exc:
        raise ValueError(f"Unsafe relative path: {relative_path}") from exc
    return target


def safe_write(root: Path, relative_path: str, text: str) -> Path:
    target = safe_target(root, relative_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    return target


def write_request_files(
    project_dir: Path, request: dict[str, Any]
) -> list[Path]:
    written: list[Path] = []
    if "files" in request:
        files = request["files"]
        if not isinstance(files, list) or not files:
            raise ValueError("files must be a non-empty list.")
        for item in files:
            if not isinstance(item, dict):
                raise ValueError("Each files item must be a JSON object.")
            relative_path = item.get("path")
            content = item.get("content", "")
            if not isinstance(relative_path, str) or not isinstance(content, str):
                raise ValueError(
                    "Each file needs string path and content values."
                )
            actual = sha256_bytes(content.encode("utf-8"))
            expected = item.get("sha256")
            if expected and not hmac.compare_digest(str(expected), actual):
                raise ChecksumMismatch(
                    f"SHA256 mismatch for {relative_path}."
                )
            written.append(safe_write(project_dir, relative_path, content))
    else:
        code = request.get("code", "")
        if not isinstance(code, str) or not code.strip():
            raise ValueError(
                "Request must include non-empty code or files."
            )
        actual = sha256_bytes(code.encode("utf-8"))
        expected = request.get("sha256")
        if expected and not hmac.compare_digest(str(expected), actual):
            raise ChecksumMismatch("SHA256 check failed for code.")
        written.append(safe_write(project_dir, "Program.cpp", code))

    sources = sorted(
        path
        for path in project_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in {".c", ".cc", ".cpp", ".cxx"}
    )
    if not sources:
        raise ValueError(
            "No C++ source file was provided. Send code or at least one "
            ".c/.cc/.cpp/.cxx file."
        )
    return sources


def normalize_args(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item) for item in value]
    raise ValueError("args must be a list of strings.")


def normalize_extra_libraries(value: Any) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, list):
        raise ValueError("libraries must be a list of .lib file names.")

    libraries: list[str] = []
    for item in value:
        name = str(item)
        if not SAFE_LIBRARY_NAME.fullmatch(name):
            raise ValueError(
                "Each libraries item must be a plain .lib file name "
                f"without a directory: {name!r}"
            )
        libraries.append(name)
    return libraries


def find_case_insensitive_file(directory: Path, name: str) -> Path | None:
    expected = name.casefold()
    try:
        for child in directory.iterdir():
            if child.is_file() and child.name.casefold() == expected:
                return child
    except OSError:
        return None
    return None


def validate_wmx3_layout(wmx3_root: Path) -> dict[str, Any]:
    include_dir = wmx3_root / "Include"
    lib_dir = wmx3_root / "Lib"
    problems: list[str] = []

    if not include_dir.is_dir():
        problems.append(f"WMX3 Include directory not found: {include_dir}")
    if not lib_dir.is_dir():
        problems.append(f"WMX3 Lib directory not found: {lib_dir}")

    if include_dir.is_dir():
        required_header = find_case_insensitive_file(
            include_dir, "WMX3Api.h"
        )
        if required_header is None:
            problems.append(
                f"Required header WMX3Api.h not found in {include_dir}"
            )

    found_libraries: dict[str, Path] = {}
    if lib_dir.is_dir():
        for library in WMX3_LIBRARIES:
            found = find_case_insensitive_file(lib_dir, library)
            if found is not None:
                found_libraries[library.casefold()] = found
        for required in REQUIRED_WMX3_LIBRARIES:
            if required not in found_libraries:
                problems.append(
                    f"Required library {required} not found in {lib_dir}"
                )
        if find_case_insensitive_file(lib_dir, "IMDll.dll") is None:
            problems.append(
                f"Required runtime IMDll.dll not found in {lib_dir}"
            )

    if problems:
        raise FileNotFoundError("\n".join(problems))

    selected_libraries = [
        found_libraries[name.casefold()].name
        for name in WMX3_LIBRARIES
        if name.casefold() in found_libraries
    ]
    missing_optional = [
        name
        for name in WMX3_LIBRARIES
        if name.casefold() not in found_libraries
        and name.casefold() not in REQUIRED_WMX3_LIBRARIES
    ]
    return {
        "include_dir": include_dir,
        "lib_dir": lib_dir,
        "libraries": selected_libraries,
        "missing_optional_libraries": missing_optional,
    }


def environment_value(env: dict[str, str], name: str) -> str:
    expected = name.casefold()
    for key, value in env.items():
        if key.casefold() == expected:
            return value
    return ""


def set_environment_value(
    env: dict[str, str], name: str, value: str
) -> None:
    matching_keys = [
        key for key in env if key.casefold() == name.casefold()
    ]
    target_key = matching_keys[0] if matching_keys else name
    for key in matching_keys[1:]:
        del env[key]
    env[target_key] = value


def candidate_vswhere_paths() -> list[Path]:
    candidates: list[Path] = []
    on_path = shutil.which("vswhere.exe") or shutil.which("vswhere")
    if on_path:
        candidates.append(Path(on_path))

    for variable in ("ProgramFiles(x86)", "ProgramFiles"):
        base = os.environ.get(variable)
        if base:
            candidates.append(
                Path(base)
                / "Microsoft Visual Studio"
                / "Installer"
                / "vswhere.exe"
            )

    unique: list[Path] = []
    seen: set[str] = set()
    for candidate in candidates:
        key = str(candidate).casefold()
        if key not in seen:
            seen.add(key)
            unique.append(candidate)
    return unique


def find_vcvars_with_vswhere(arch: str) -> Path | None:
    batch_name = "vcvars64.bat" if arch == "x64" else "vcvars32.bat"
    for vswhere in candidate_vswhere_paths():
        if not vswhere.is_file():
            continue
        result = subprocess.run(
            [
                str(vswhere),
                "-latest",
                "-products",
                "*",
                "-requires",
                "Microsoft.VisualStudio.Component.VC.Tools.x86.x64",
                "-property",
                "installationPath",
            ],
            capture_output=True,
        )
        if result.returncode != 0:
            continue
        output, _ = decode_text_bytes(result.stdout or b"")
        lines = [line.strip() for line in output.splitlines() if line.strip()]
        if not lines:
            continue
        candidate = (
            Path(lines[-1])
            / "VC"
            / "Auxiliary"
            / "Build"
            / batch_name
        )
        if candidate.is_file():
            return candidate
    return None


def find_vcvars(arch: str, explicit: Path | None = None) -> Path:
    if explicit is not None:
        candidate = explicit.expanduser().resolve()
        if not candidate.is_file():
            raise FileNotFoundError(
                f"Visual C++ environment batch file not found: {candidate}"
            )
        return candidate

    vs_install_dir = os.environ.get("VSINSTALLDIR")
    if vs_install_dir:
        batch_name = "vcvars64.bat" if arch == "x64" else "vcvars32.bat"
        candidate = (
            Path(vs_install_dir)
            / "VC"
            / "Auxiliary"
            / "Build"
            / batch_name
        )
        if candidate.is_file():
            return candidate

    candidate = find_vcvars_with_vswhere(arch)
    if candidate is not None:
        return candidate

    raise FileNotFoundError(
        "Microsoft Visual C++ Build Tools were not found. Install the "
        "'Desktop development with C++' workload, run this receiver from a "
        "Developer Command Prompt, or pass --vcvars."
    )


def load_vcvars_environment(vcvars: Path, arch: str) -> dict[str, str]:
    if os.name != "nt":
        raise OSError(
            "The WMX3 C++ receiver can compile only on Windows with MSVC."
        )

    argument = ""
    if vcvars.name.casefold() == "vcvarsall.bat":
        argument = f" {arch}"
    command = f'call "{vcvars}"{argument} >nul && set'
    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
    )
    if result.returncode != 0:
        stdout, _ = decode_text_bytes(result.stdout or b"")
        stderr, _ = decode_text_bytes(result.stderr or b"")
        raise RuntimeError(
            f"Failed to initialize the MSVC environment with {vcvars}.\n"
            f"{stdout}\n{stderr}"
        )

    output, _ = decode_text_bytes(result.stdout or b"")
    env = os.environ.copy()
    for line in output.splitlines():
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        if key:
            set_environment_value(env, key, value)
    return env


def prepare_msvc_environment(
    arch: str, explicit_vcvars: Path | None
) -> tuple[dict[str, str], Path, Path | None]:
    if explicit_vcvars is None:
        current_cl = shutil.which("cl.exe") or shutil.which("cl")
        if current_cl:
            env = os.environ.copy()
            set_environment_value(env, "VSLANG", "1033")
            return env, Path(current_cl), None

    vcvars = find_vcvars(arch, explicit_vcvars)
    env = load_vcvars_environment(vcvars, arch)
    set_environment_value(env, "VSLANG", "1033")
    path_value = environment_value(env, "PATH")
    cl_path = shutil.which("cl.exe", path=path_value) or shutil.which(
        "cl", path=path_value
    )
    if not cl_path:
        raise FileNotFoundError(
            f"cl.exe was not added to PATH by {vcvars}."
        )
    return env, Path(cl_path), vcvars


def select_libraries(
    layout: dict[str, Any], extra_libraries: list[str]
) -> list[str]:
    selected: list[str] = [
        *layout["libraries"],
        *MSVC_COMPATIBILITY_LIBRARIES,
        *extra_libraries,
    ]
    result: list[str] = []
    seen: set[str] = set()
    for name in selected:
        key = name.casefold()
        if key not in seen:
            seen.add(key)
            result.append(name)
    return result


def copy_runtime_dlls(lib_dir: Path, output_dir: Path) -> list[Path]:
    copied: list[Path] = []
    output_dir.mkdir(parents=True, exist_ok=True)
    for dll in sorted(lib_dir.glob("*.dll")):
        destination = output_dir / dll.name
        shutil.copy2(dll, destination)
        copied.append(destination)
    return copied


def read_file_with_retry(
    path: Path, attempts: int = 20, delay: float = 0.25
) -> bytes:
    last_exc: Exception | None = None
    for _ in range(attempts):
        try:
            return path.read_bytes()
        except OSError as exc:
            last_exc = exc
            time.sleep(delay)
    if last_exc is not None:
        raise last_exc
    return b""


def collect_artifacts(
    project_dir: Path, patterns: list[str], max_total_bytes: int
) -> list[dict[str, Any]]:
    paths: list[Path] = []
    for pattern in patterns:
        if os.path.isabs(pattern):
            matches = [Path(item) for item in glob.glob(pattern, recursive=True)]
        else:
            matches = list(project_dir.glob(pattern))
        for path in matches:
            if path.is_file() and path not in paths:
                paths.append(path)

    artifacts: list[dict[str, Any]] = []
    total = 0
    for path in sorted(paths):
        try:
            data = read_file_with_retry(path)
        except OSError as exc:
            artifacts.append({"path": str(path), "error": repr(exc)})
            continue

        size = len(data)
        content_data = data
        source_encoding = ""
        if path.suffix.lower() in TEXT_ARTIFACT_SUFFIXES:
            text, source_encoding = decode_text_bytes(data)
            content_data = text.encode("utf-8")
        remaining = max(0, max_total_bytes - total)
        payload = content_data[:remaining]
        total += len(payload)
        try:
            relative_path = str(
                path.resolve().relative_to(project_dir.resolve())
            )
        except ValueError:
            relative_path = path.name
        item: dict[str, Any] = {
            "path": str(path),
            "relative_path": relative_path,
            "size": size,
            "sha256": sha256_bytes(data),
            "truncated": len(payload) < len(content_data),
            "content_b64": base64.b64encode(payload).decode("ascii"),
        }
        if source_encoding:
            item["content_encoding"] = "utf-8"
            item["source_encoding"] = source_encoding
            item["content_size"] = len(content_data)
        try:
            item["text_preview"] = payload.decode("utf-8")[:4000]
        except UnicodeDecodeError:
            pass
        artifacts.append(item)
    return artifacts


def build_cpp_program(
    project_dir: Path,
    sources: list[Path],
    project_name: str,
    layout: dict[str, Any],
    args: argparse.Namespace,
    request: dict[str, Any],
) -> tuple[dict[str, Any], Path, dict[str, str], list[Path]]:
    compiler_env, cl_path, vcvars = prepare_msvc_environment(
        args.arch, args.vcvars
    )
    output_dir = project_dir / "bin" / args.arch / "Release"
    output_dir.mkdir(parents=True, exist_ok=True)
    exe_path = output_dir / f"{project_name}.exe"
    pdb_path = output_dir / f"{project_name}.pdb"

    extra_libraries = normalize_extra_libraries(request.get("libraries"))
    libraries = select_libraries(layout, extra_libraries)
    command = [
        str(cl_path),
        "/nologo",
        "/EHsc",
        f"/std:{args.cpp_standard}",
        "/utf-8",
        "/MD",
        "/W4",
        "/Zi",
        "/Od",
        f"/I{project_dir}",
        f"/I{layout['include_dir']}",
        *[str(source) for source in sources],
        f"/Fe{exe_path}",
        f"/Fd{pdb_path}",
        "/link",
        f"/LIBPATH:{layout['lib_dir']}",
        *libraries,
    ]

    build_timeout = float(
        request.get("build_timeout", args.build_timeout)
    )
    build = run_process(
        command, project_dir, build_timeout, compiler_env
    )
    build["compiler"] = str(cl_path)
    build["vcvars"] = str(vcvars) if vcvars is not None else None
    build["sources"] = [
        str(source.relative_to(project_dir)) for source in sources
    ]
    build["libraries"] = libraries
    build["missing_optional_libraries"] = layout[
        "missing_optional_libraries"
    ]

    copied_dlls: list[Path] = []
    if build["returncode"] == 0:
        if not exe_path.is_file():
            build["status"] = "error"
            build["returncode"] = None
            build["stderr"] = (
                build.get("stderr", "")
                + f"\nBuild reported success but executable was not found: "
                f"{exe_path}"
            ).strip()
        else:
            copied_dlls = copy_runtime_dlls(
                layout["lib_dir"], output_dir
            )
    return build, exe_path, compiler_env, copied_dlls


def sanitize_project_name(value: Any) -> str:
    candidate = str(value or "RemoteWmx3CppProgram")
    if not SAFE_PROJECT_NAME.fullmatch(candidate):
        return "RemoteWmx3CppProgram"
    return candidate


def token_is_valid(expected: str, supplied: Any) -> bool:
    if not expected:
        return True
    return isinstance(supplied, str) and hmac.compare_digest(
        expected, supplied
    )


def run_cpp_request(
    request: dict[str, Any], args: argparse.Namespace
) -> dict[str, Any]:
    request_started_at = time.perf_counter()
    if request.get("type") != "wmx3_cpp_code":
        return {
            "status": "error",
            "stderr": (
                f"Unsupported request type: {request.get('type')!r}; "
                "expected 'wmx3_cpp_code'."
            ),
            "returncode": None,
        }
    if not token_is_valid(args.token, request.get("token")):
        return {
            "status": "error",
            "stderr": "Invalid token.",
            "returncode": None,
        }

    project_name = sanitize_project_name(request.get("project_name"))
    run_id = time.strftime("%Y%m%d_%H%M%S_") + uuid.uuid4().hex[:8]
    project_dir = args.run_root / f"run_{run_id}"
    project_dir.mkdir(parents=True, exist_ok=False)

    response: dict[str, Any] = {
        "status": "error",
        "run_dir": str(project_dir),
        "returncode": None,
        "sha256_ok": None,
    }
    try:
        sources = write_request_files(project_dir, request)
        response["sha256_ok"] = True
        layout = validate_wmx3_layout(args.wmx3_root)
        build, exe_path, compiler_env, copied_dlls = build_cpp_program(
            project_dir,
            sources,
            project_name,
            layout,
            args,
            request,
        )
        response["build"] = build
        response["runtime_dlls"] = [path.name for path in copied_dlls]
        if build["returncode"] != 0:
            response["status"] = (
                "build_timeout"
                if build["status"] == "timeout"
                else "build_error"
            )
            return response

        env = compiler_env.copy()
        set_environment_value(
            env, "WMX3_REMOTE_RUN_DIR", str(project_dir)
        )
        set_environment_value(env, "WMX3_ROOT", str(args.wmx3_root))
        current_path = environment_value(env, "PATH")
        set_environment_value(
            env,
            "PATH",
            os.pathsep.join(
                [
                    str(exe_path.parent),
                    str(layout["lib_dir"]),
                    str(args.wmx3_root),
                    current_path,
                ]
            ),
        )

        run_args = normalize_args(request.get("args"))
        timeout = float(request.get("timeout", args.timeout))
        timer_policy = getattr(args, "_engine_timer_policy", None)
        if timer_policy is not None:
            response["engine_timer_policy"] = {
                "before_run": timer_policy.refresh(require_success=True),
            }
        run = run_process_with_file_capture(
            [str(exe_path), *run_args],
            project_dir,
            timeout,
            env,
            isolate_process_tree=args.isolate_tasks,
        )
        response["run"] = run
        response["returncode"] = run["returncode"]
        response["status"] = run["status"]
        if timer_policy is not None:
            response["engine_timer_policy"]["after_run"] = timer_policy.refresh(require_success=True)
        return response
    except ChecksumMismatch as exc:
        response["sha256_ok"] = False
        response["status"] = "error"
        response["stderr"] = str(exc)
        return response
    except Exception as exc:
        response["status"] = "error"
        response["stderr"] = repr(exc)
        return response
    finally:
        patterns = request.get("collect_globs") or DEFAULT_COLLECT_GLOBS
        if not isinstance(patterns, list):
            patterns = DEFAULT_COLLECT_GLOBS
        artifact_started_at = time.perf_counter()
        response["artifacts"] = collect_artifacts(
            project_dir,
            [str(pattern) for pattern in patterns],
            args.max_artifact_bytes,
        )
        response["timing"] = {
            "build_seconds": (response.get("build") or {}).get(
                "elapsed_seconds"
            ),
            "run_seconds": (response.get("run") or {}).get(
                "elapsed_seconds"
            ),
            "artifact_collection_seconds": (
                time.perf_counter() - artifact_started_at
            ),
            "receiver_total_seconds": (
                time.perf_counter() - request_started_at
            ),
        }
        if args.clean and response.get("status") == "ok":
            shutil.rmtree(project_dir, ignore_errors=True)


def handle_client(
    conn: socket.socket,
    address: tuple[str, int],
    args: argparse.Namespace,
) -> None:
    try:
        request = recv_packet(
            conn, args.max_packet_bytes, args.receive_timeout
        )
        response = run_cpp_request(request, args)
        send_packet(conn, response, args.send_timeout)
        print(
            f"Handled {address}: {response.get('status')} "
            f"run_dir={response.get('run_dir')}",
            flush=True,
        )
    except PacketSendTimeout as exc:
        print(f"Failed sending to {address}: {exc}", flush=True)
    except Exception as exc:
        try:
            send_packet(
                conn,
                {
                    "status": "error",
                    "returncode": None,
                    "stderr": repr(exc),
                },
                args.send_timeout,
            )
        except Exception:
            pass
        print(f"Failed {address}: {exc!r}", flush=True)


def check_environment(args: argparse.Namespace) -> None:
    layout = validate_wmx3_layout(args.wmx3_root)
    compiler_env, cl_path, vcvars = prepare_msvc_environment(
        args.arch, args.vcvars
    )
    path_value = environment_value(compiler_env, "PATH")

    print("WMX3 C++ receiver environment check: OK")
    print(f"WMX3 root: {args.wmx3_root}")
    print(f"Include: {layout['include_dir']}")
    print(f"Lib: {layout['lib_dir']}")
    print(f"Architecture: {args.arch}")
    print(f"Compiler: {cl_path}")
    print(f"vcvars: {vcvars or '(already initialized)'}")
    print("WMX3 libraries:")
    for library in layout["libraries"]:
        print(f"  - {library}")
    if layout["missing_optional_libraries"]:
        print("Optional WMX3 libraries not present:")
        for library in layout["missing_optional_libraries"]:
            print(f"  - {library}")
    print(f"Compiler PATH initialized: {bool(path_value)}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Receive C++ source from a remote client, compile/run it with "
            "the installed native WMX3 SDK libraries, and return logs."
        )
    )
    parser.add_argument("--host", default=DEFAULT_HOST)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument(
        "--wmx3-root", type=Path, default=Path(DEFAULT_WMX3_ROOT)
    )
    parser.add_argument(
        "--run-root", type=Path, default=DEFAULT_RUN_ROOT
    )
    parser.add_argument(
        "--arch", choices=("x64", "x86"), default="x64"
    )
    parser.add_argument(
        "--cpp-standard",
        choices=("c++14", "c++17", "c++20", "c++latest"),
        default="c++17",
    )
    parser.add_argument(
        "--vcvars",
        type=Path,
        help=(
            "Optional path to vcvars64.bat, vcvars32.bat, or "
            "vcvarsall.bat. By default Visual Studio is discovered "
            "through vswhere.exe."
        ),
    )
    parser.add_argument("--timeout", type=float, default=300.0)
    parser.add_argument("--build-timeout", type=float, default=120.0)
    parser.add_argument(
        "--max-packet-bytes", type=int, default=MAX_PACKET_BYTES
    )
    parser.add_argument(
        "--receive-timeout",
        type=float,
        default=DEFAULT_RECEIVE_TIMEOUT,
        help="Maximum seconds allowed to receive one complete request.",
    )
    parser.add_argument(
        "--send-timeout",
        type=float,
        default=DEFAULT_SEND_TIMEOUT,
        help="Maximum seconds allowed to send one complete response.",
    )
    parser.add_argument(
        "--no-task-isolation",
        dest="isolate_tasks",
        action="store_false",
        help=(
            "Do not place executed programs in a kill-on-close Windows "
            "Job Object. Task isolation is enabled by default."
        ),
    )
    parser.add_argument(
        "--max-artifact-bytes", type=int, default=MAX_ARTIFACT_BYTES
    )
    parser.add_argument(
        "--token",
        default="",
        help="Optional shared token required in requests.",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Delete successful run directories after sending the response.",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help=(
            "Validate WMX3/MSVC paths and exit without opening the TCP port."
        ),
    )
    parser.add_argument(
        "--no-engine-timer-policy",
        action="store_true",
        help="Disable the engine high-resolution timer policy monitor (enabled by default).",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.wmx3_root = args.wmx3_root.expanduser().resolve()
    args.run_root = args.run_root.expanduser().resolve()
    if not 0 < args.receive_timeout < float("inf"):
        parser.error("--receive-timeout must be a positive finite number.")
    if not 0 < args.send_timeout < float("inf"):
        parser.error("--send-timeout must be a positive finite number.")

    if args.check_only:
        check_environment(args)
        return

    # Validate before opening the port so configuration failures are immediate.
    validate_wmx3_layout(args.wmx3_root)
    args.run_root.mkdir(parents=True, exist_ok=True)
    if not args.token:
        print(
            "WARNING: no --token was configured. This service compiles and "
            "runs received native code; do not expose it to an untrusted "
            "network.",
            flush=True,
        )

    args._engine_timer_policy = (
        None if args.no_engine_timer_policy
        else EngineTimerPolicyMonitor(args.wmx3_root)
    )
    with (args._engine_timer_policy or nullcontext()), socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((args.host, args.port))
        server.listen(5)
        print(
            f"Windows WMX3 C++ receiver listening on "
            f"{args.host}:{args.port}",
            flush=True,
        )
        print(f"WMX3 root: {args.wmx3_root}", flush=True)
        print(f"Run root: {args.run_root}", flush=True)
        print(
            f"Architecture: {args.arch}; C++ standard: "
            f"{args.cpp_standard}",
            flush=True,
        )
        print(
            "Task isolation: "
            + ("enabled" if args.isolate_tasks else "disabled"),
            flush=True,
        )
        while True:
            conn, address = server.accept()
            with conn:
                handle_client(conn, address, args)


if __name__ == "__main__":
    main()
