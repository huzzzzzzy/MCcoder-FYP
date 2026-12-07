from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import socket
import struct
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Mapping, Optional, Sequence, Tuple

from experiment.shared.userlib.wmx3_local_vm import resolve_vm_endpoint


Endpoint = Tuple[str, int]
ProgressCallback = Callable[[str, Mapping[str, Any]], None]

def _load_repo_dotenv() -> None:
    try:
        from dotenv import load_dotenv
    except ImportError:
        return

    env_path = Path(__file__).resolve().parents[3] / ".env"
    if env_path.is_file():
        load_dotenv(env_path, override=False)


def _required_environment_value(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value:
        raise ValueError(f"{name} is missing or empty in .env.")
    return value


def _required_environment_float(name: str) -> float:
    try:
        value = float(_required_environment_value(name))
    except ValueError as exc:
        raise ValueError(f"{name} must be a number in .env.") from exc
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero in .env.")
    return value


_load_repo_dotenv()

DEFAULT_CPP_ENDPOINT: Endpoint = resolve_vm_endpoint()
DEFAULT_CPP_TOKEN = os.getenv("WMX3_VM_TOKEN", "").strip()
DEFAULT_CPP_RUN_TIMEOUT = _required_environment_float(
    "WMX3_RUN_TIMEOUT"
)
DEFAULT_CPP_RESPONSE_TIMEOUT = _required_environment_float(
    "WMX3_RESPONSE_TIMEOUT"
)
# Backward-compatible public name used by existing callers for the remote
# Program.cpp execution timeout.  Response waiting has its own larger budget.
DEFAULT_CPP_TIMEOUT = DEFAULT_CPP_RUN_TIMEOUT
DEFAULT_CPP_CONNECT_TIMEOUT = 10.0

_MSVC_MISSING_PDB_WARNING_PATTERN = re.compile(
    r"\bwarning\s+LNK4099\b",
    re.IGNORECASE,
)


def filter_missing_pdb_warnings(text: str) -> str:
    """Remove MSVC LNK4099 missing-PDB warning lines from build output."""
    if not text:
        return ""
    return "".join(
        line
        for line in text.splitlines(keepends=True)
        if not _MSVC_MISSING_PDB_WARNING_PATTERN.search(line)
    )


@dataclass(frozen=True)
class RemoteCommandResult:
    """Build or run command result returned by the Windows receiver."""

    returncode: Optional[int] = None
    stdout: str = ""
    stderr: str = ""
    raw: dict[str, Any] = field(default_factory=dict, repr=False)

    @classmethod
    def from_payload(cls, payload: Optional[dict[str, Any]]) -> Optional["RemoteCommandResult"]:
        if not payload:
            return None

        return cls(
            returncode=payload.get("returncode"),
            stdout=filter_missing_pdb_warnings(
                payload.get("stdout", "") or ""
            ),
            stderr=filter_missing_pdb_warnings(
                payload.get("stderr", "") or ""
            ),
            raw=dict(payload),
        )


@dataclass(frozen=True)
class RemoteArtifact:
    """File artifact returned by the Windows receiver."""

    relative_path: str
    content: bytes
    raw: dict[str, Any] = field(default_factory=dict, repr=False)

    @property
    def text(self) -> str:
        return self.content.decode("utf-8", errors="replace")

    @classmethod
    def from_payload(cls, payload: dict[str, Any]) -> "RemoteArtifact":
        content_b64 = payload.get("content_b64", "") or ""
        return cls(
            relative_path=payload.get("relative_path", "artifact.bin") or "artifact.bin",
            content=base64.b64decode(content_b64),
            raw=dict(payload),
        )

    def save_to(self, out_dir: str | Path) -> Path:
        destination = _safe_artifact_path(Path(out_dir), self.relative_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(self.content)
        return destination


@dataclass(frozen=True)
class Wmx3CppRunResult:
    """Structured response from a remote native WMX3 C++ run."""

    status: str
    sha256_ok: Optional[bool]
    build: Optional[RemoteCommandResult]
    run: Optional[RemoteCommandResult]
    artifacts: list[RemoteArtifact]
    raw_response: dict[str, Any] = field(default_factory=dict, repr=False)

    @classmethod
    def from_response(cls, response: dict[str, Any]) -> "Wmx3CppRunResult":
        return cls(
            status=response.get("status", "unknown") or "unknown",
            sha256_ok=response.get("sha256_ok"),
            build=RemoteCommandResult.from_payload(response.get("build")),
            run=RemoteCommandResult.from_payload(response.get("run")),
            artifacts=[RemoteArtifact.from_payload(item) for item in response.get("artifacts", [])],
            raw_response=dict(response),
        )

    @property
    def ok(self) -> bool:
        run_ok = self.run is None or self.run.returncode == 0
        build_ok = self.build is None or self.build.returncode == 0
        return self.status == "ok" and build_ok and run_ok

    def save_artifacts(self, out_dir: str | Path) -> list[Path]:
        return [artifact.save_to(out_dir) for artifact in self.artifacts]

    def require_success(self) -> "Wmx3CppRunResult":
        if self.ok:
            return self

        parts = [f"remote WMX3 C++ run failed with status={self.status!r}"]
        if self.build is not None:
            parts.append(f"build.returncode={self.build.returncode}")
            build_stderr = filter_missing_pdb_warnings(self.build.stderr).strip()
            if build_stderr:
                parts.append("build.stderr=" + build_stderr)
        if self.run is not None:
            parts.append(f"run.returncode={self.run.returncode}")
            run_stderr = filter_missing_pdb_warnings(self.run.stderr).strip()
            if run_stderr:
                parts.append("run.stderr=" + run_stderr)
        if "stderr" in self.raw_response and self.raw_response.get("stderr"):
            response_stderr = filter_missing_pdb_warnings(
                str(self.raw_response.get("stderr"))
            ).strip()
            if response_stderr:
                parts.append("stderr=" + response_stderr)

        raise RuntimeError("\n".join(parts))


@dataclass(frozen=True)
class Wmx3CppSender:
    """Reusable client restricted to the configured local Windows VM."""

    endpoint: Endpoint = DEFAULT_CPP_ENDPOINT
    token: str = field(default=DEFAULT_CPP_TOKEN, repr=False)
    timeout: float = DEFAULT_CPP_TIMEOUT
    connect_timeout: float = DEFAULT_CPP_CONNECT_TIMEOUT
    response_timeout: float = DEFAULT_CPP_RESPONSE_TIMEOUT

    def run_code(
        self,
        code_text: str,
        *,
        args: Optional[Sequence[str]] = None,
        out_dir: Optional[str | Path] = None,
        progress_callback: Optional[ProgressCallback] = None,
    ) -> Wmx3CppRunResult:
        return send_wmx3_cpp_code(
            code_text,
            endpoint=self.endpoint,
            token=self.token,
            args=args,
            timeout=self.timeout,
            connect_timeout=self.connect_timeout,
            response_timeout=self.response_timeout,
            out_dir=out_dir,
            progress_callback=progress_callback,
        )

    def run_file(
        self,
        file_path: str | Path,
        *,
        args: Optional[Sequence[str]] = None,
        out_dir: Optional[str | Path] = None,
        progress_callback: Optional[ProgressCallback] = None,
    ) -> Wmx3CppRunResult:
        return send_wmx3_cpp_file(
            file_path,
            endpoint=self.endpoint,
            token=self.token,
            args=args,
            timeout=self.timeout,
            connect_timeout=self.connect_timeout,
            response_timeout=self.response_timeout,
            out_dir=out_dir,
            progress_callback=progress_callback,
        )


def _send_json_packet(sock: socket.socket, payload: dict[str, Any]) -> None:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    sock.sendall(struct.pack("!Q", len(data)))
    sock.sendall(data)


def _recv_exact(sock: socket.socket, size: int) -> bytes:
    chunks: list[bytes] = []
    remaining = size
    while remaining:
        chunk = sock.recv(remaining)
        if not chunk:
            raise ConnectionError("Socket closed before enough data was received.")
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def _recv_json_packet(sock: socket.socket) -> dict[str, Any]:
    size = struct.unpack("!Q", _recv_exact(sock, 8))[0]
    data = _recv_exact(sock, size)
    return json.loads(data.decode("utf-8"))


def _emit_progress(
    callback: Optional[ProgressCallback],
    stage: str,
    **detail: Any,
) -> None:
    if callback is None:
        return
    try:
        callback(stage, detail)
    except Exception:
        # Diagnostics must never interrupt code transfer or a hardware cleanup path.
        pass


def _safe_artifact_path(out_dir: Path, relative_path: str) -> Path:
    normalized = (relative_path or "artifact.bin").replace("\\", "/")
    artifact_path = PurePosixPath(normalized)
    parts = artifact_path.parts

    # Returned artifact names are untrusted protocol input. Reject path forms
    # that could escape the requested output directory instead of silently
    # rewriting them to a different destination.
    has_windows_drive = bool(re.match(r"^[A-Za-z]:", normalized))
    if (
        not parts
        or artifact_path.is_absolute()
        or bool(artifact_path.anchor)
        or has_windows_drive
        or any(part == ".." for part in parts)
    ):
        raise ValueError("Artifact path must be a relative path inside out_dir.")

    resolved_out_dir = out_dir.resolve()
    destination = resolved_out_dir.joinpath(*parts).resolve()
    try:
        destination.relative_to(resolved_out_dir)
    except ValueError as exc:
        raise ValueError("Artifact path must remain inside out_dir.") from exc
    return destination


def _send_wmx3_code(
    code_text: str,
    *,
    request_type: str,
    receiver_name: str,
    endpoint: Endpoint = DEFAULT_CPP_ENDPOINT,
    token: str = DEFAULT_CPP_TOKEN,
    args: Optional[Sequence[str]] = None,
    timeout: float = DEFAULT_CPP_TIMEOUT,
    connect_timeout: float = DEFAULT_CPP_CONNECT_TIMEOUT,
    response_timeout: float = DEFAULT_CPP_RESPONSE_TIMEOUT,
    out_dir: Optional[str | Path] = None,
    progress_callback: Optional[ProgressCallback] = None,
) -> Wmx3CppRunResult:
    """Send one complete program only to the configured Windows VM receiver."""
    endpoint = resolve_vm_endpoint(*endpoint)
    code_bytes = code_text.encode("utf-8")
    payload: dict[str, Any] = {
        "type": request_type,
        "code": code_text,
        "sha256": hashlib.sha256(code_bytes).hexdigest(),
        "args": list(args or []),
        "timeout": timeout,
    }
    if token:
        payload["token"] = token

    host, port = endpoint
    endpoint_label = f"{host}:{port}"
    _emit_progress(
        progress_callback,
        "connect.start",
        endpoint=endpoint_label,
        connect_timeout_s=connect_timeout,
    )
    try:
        connection = socket.create_connection(endpoint, timeout=connect_timeout)
    except TimeoutError as exc:
        _emit_progress(
            progress_callback,
            "connect.error",
            endpoint=endpoint_label,
            error_type=type(exc).__name__,
        )
        raise TimeoutError(
            f"Timed out connecting to the WMX3 {receiver_name} receiver at "
            f"{endpoint_label} after {connect_timeout:g} seconds "
            "(connect timeout)."
        ) from exc
    except OSError as exc:
        _emit_progress(
            progress_callback,
            "connect.error",
            endpoint=endpoint_label,
            error_type=type(exc).__name__,
        )
        raise ConnectionError(
            f"Could not connect to the WMX3 {receiver_name} receiver at "
            f"{endpoint_label} using a {connect_timeout:g}-second connect timeout: {exc}"
        ) from exc

    with connection as sock:
        _emit_progress(progress_callback, "connect.done", endpoint=endpoint_label)
        # Queue waiting happens before this function under the local FIFO gate.
        # The response timeout includes remote build, run, artifact collection,
        # and transfer, so it must have headroom beyond the program run timeout.
        sock.settimeout(response_timeout)
        _emit_progress(
            progress_callback,
            "send.start",
            program_bytes=len(code_bytes),
            sha256=payload["sha256"],
        )
        try:
            _send_json_packet(sock, payload)
        except Exception as exc:
            _emit_progress(
                progress_callback,
                "send.error",
                error_type=type(exc).__name__,
            )
            raise
        _emit_progress(progress_callback, "send.done", program_bytes=len(code_bytes))
        _emit_progress(
            progress_callback,
            "response.wait",
            result_timeout_s=response_timeout,
            remote_run_timeout_s=timeout,
        )
        try:
            response = _recv_json_packet(sock)
            if not isinstance(response, dict):
                raise ValueError(
                    f"WMX3 {receiver_name} receiver response must be a JSON object."
                )
            result = Wmx3CppRunResult.from_response(response)
        except TimeoutError as exc:
            _emit_progress(
                progress_callback,
                "response.error",
                error_type=type(exc).__name__,
            )
            raise TimeoutError(
                f"Timed out waiting for the WMX3 {receiver_name} receiver "
                "response after "
                f"{response_timeout:g} seconds. The remote program run timeout "
                f"is {timeout:g} seconds; local FIFO queue time is excluded."
            ) from exc
        except Exception as exc:
            _emit_progress(
                progress_callback,
                "response.error",
                error_type=type(exc).__name__,
            )
            raise
        _emit_progress(
            progress_callback,
            "response.received",
            status=response.get("status", "unknown"),
        )

    if out_dir is not None:
        _emit_progress(
            progress_callback,
            "artifacts.save.start",
            artifact_count=len(result.artifacts),
        )
        try:
            result.save_artifacts(out_dir)
        except Exception as exc:
            _emit_progress(
                progress_callback,
                "artifacts.save.error",
                artifact_count=len(result.artifacts),
                error_type=type(exc).__name__,
            )
            raise
        _emit_progress(
            progress_callback,
            "artifacts.saved",
            artifact_count=len(result.artifacts),
        )
    return result


def send_wmx3_cpp_code(
    code_text: str,
    *,
    endpoint: Endpoint = DEFAULT_CPP_ENDPOINT,
    token: str = DEFAULT_CPP_TOKEN,
    args: Optional[Sequence[str]] = None,
    timeout: float = DEFAULT_CPP_TIMEOUT,
    connect_timeout: float = DEFAULT_CPP_CONNECT_TIMEOUT,
    response_timeout: float = DEFAULT_CPP_RESPONSE_TIMEOUT,
    out_dir: Optional[str | Path] = None,
    progress_callback: Optional[ProgressCallback] = None,
) -> Wmx3CppRunResult:
    """Send a complete Program.cpp to the Windows native WMX3 C++ receiver."""
    return _send_wmx3_code(
        code_text,
        request_type="wmx3_cpp_code",
        receiver_name="C++",
        endpoint=endpoint,
        token=token,
        args=args,
        timeout=timeout,
        connect_timeout=connect_timeout,
        response_timeout=response_timeout,
        out_dir=out_dir,
        progress_callback=progress_callback,
    )


def send_wmx3_cpp_file(
    file_path: str | Path,
    *,
    endpoint: Endpoint = DEFAULT_CPP_ENDPOINT,
    token: str = DEFAULT_CPP_TOKEN,
    args: Optional[Sequence[str]] = None,
    timeout: float = DEFAULT_CPP_TIMEOUT,
    connect_timeout: float = DEFAULT_CPP_CONNECT_TIMEOUT,
    response_timeout: float = DEFAULT_CPP_RESPONSE_TIMEOUT,
    out_dir: Optional[str | Path] = None,
    progress_callback: Optional[ProgressCallback] = None,
) -> Wmx3CppRunResult:
    """Read a local Program.cpp file and send it to the WMX3 C++ receiver."""
    code_text = Path(file_path).read_text(encoding="utf-8")
    return send_wmx3_cpp_code(
        code_text,
        endpoint=endpoint,
        token=token,
        args=args,
        timeout=timeout,
        connect_timeout=connect_timeout,
        response_timeout=response_timeout,
        out_dir=out_dir,
        progress_callback=progress_callback,
    )


def format_cpp_result(result: Wmx3CppRunResult) -> str:
    """Create a compact human-readable native C++ result summary."""
    def append_output(header: str, value: Any) -> None:
        filtered = filter_missing_pdb_warnings(str(value)).rstrip()
        if filtered:
            lines.extend([header, filtered])

    lines = [
        f"status: {result.status}",
        f"sha256_ok: {result.sha256_ok}",
    ]
    if result.build is not None:
        lines.append(f"build.returncode: {result.build.returncode}")
    if result.run is not None:
        lines.append(f"run.returncode: {result.run.returncode}")
    if result.build is not None and result.build.stdout:
        append_output("--- build.stdout ---", result.build.stdout)
    if result.build is not None and result.build.stderr:
        append_output("--- build.stderr ---", result.build.stderr)
    if result.run is not None and result.run.stdout:
        append_output("--- run.stdout ---", result.run.stdout)
    if result.run is not None and result.run.stderr:
        append_output("--- run.stderr ---", result.run.stderr)
    if result.raw_response.get("stdout"):
        append_output("--- stdout ---", result.raw_response["stdout"])
    if result.raw_response.get("stderr"):
        append_output("--- stderr ---", result.raw_response["stderr"])
    lines.append(f"artifacts: {len(result.artifacts)}")
    for artifact in result.artifacts:
        lines.append(f"- {artifact.relative_path} ({len(artifact.content)} bytes)")
    return "\n".join(lines)


__all__ = [
    "DEFAULT_CPP_CONNECT_TIMEOUT",
    "DEFAULT_CPP_ENDPOINT",
    "DEFAULT_CPP_RESPONSE_TIMEOUT",
    "DEFAULT_CPP_RUN_TIMEOUT",
    "DEFAULT_CPP_TIMEOUT",
    "DEFAULT_CPP_TOKEN",
    "RemoteArtifact",
    "RemoteCommandResult",
    "Endpoint",
    "Wmx3CppRunResult",
    "Wmx3CppSender",
    "filter_missing_pdb_warnings",
    "format_cpp_result",
    "send_wmx3_cpp_code",
    "send_wmx3_cpp_file",
]
