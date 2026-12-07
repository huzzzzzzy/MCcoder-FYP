"""Connect MCCoder to the WMX3 receiver in the local UTM Windows VM.

Running this module only checks TCP reachability. To submit C++ later, use
``make_vm_sender().run_file(path)`` after the Windows receiver is running.
"""

from __future__ import annotations

import argparse
import os
import socket
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from experiment.shared.userlib.wmx3_code_sender import Wmx3CppSender


# A 192.168.64.2 neighbor is currently visible on UTM's virtual network.
# Confirm the guest IP in Windows and override this if DHCP changes it.
DEFAULT_VM_HOST = "192.168.64.2"
DEFAULT_VM_PORT = 7788  # wmx3_cpp_receiver.py's default listening port


def _load_repo_dotenv() -> None:
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    load_dotenv(Path(__file__).resolve().parents[3] / ".env", override=False)


def resolve_vm_endpoint(
    host: str | None = None, port: int | None = None
) -> tuple[str, int]:
    """Resolve the configured VM; reject per-call redirection elsewhere."""
    _load_repo_dotenv()
    vm_host = os.getenv("WMX3_VM_HOST", DEFAULT_VM_HOST).strip()
    try:
        vm_port = int(os.getenv("WMX3_VM_PORT", str(DEFAULT_VM_PORT)))
    except (TypeError, ValueError) as exc:
        raise ValueError("WMX3_VM_PORT must be an integer") from exc
    if not vm_host:
        raise ValueError("WMX3_VM_HOST must not be empty")
    if not 1 <= vm_port <= 65535:
        raise ValueError("WMX3_VM_PORT must be between 1 and 65535")
    try:
        requested = (
            str(host).strip() if host is not None else vm_host,
            int(port) if port is not None else vm_port,
        )
    except (TypeError, ValueError) as exc:
        raise ValueError("WMX3 VM receiver port must be an integer") from exc
    if requested != (vm_host, vm_port):
        raise ValueError(
            f"WMX3 code sending is restricted to the configured VM "
            f"{vm_host}:{vm_port}; per-call endpoint overrides are disabled"
        )
    return vm_host, vm_port


def probe_vm_connection(
    host: str | None = None, port: int | None = None, timeout: float = 3.0
) -> tuple[str, int]:
    """Open and close a TCP connection; do not send a WMX3 command."""
    if timeout <= 0:
        raise ValueError("timeout must be positive")
    endpoint = resolve_vm_endpoint(host, port)
    with socket.create_connection(endpoint, timeout=timeout):
        pass
    return endpoint


def make_vm_sender(
    host: str | None = None,
    port: int | None = None,
    token: str | None = None,
) -> Wmx3CppSender:
    """Create the existing WMX3 C++ sender pointed at the local VM."""
    from experiment.shared.userlib.wmx3_code_sender import Wmx3CppSender

    endpoint = resolve_vm_endpoint(host, port)
    vm_token = token if token is not None else os.getenv("WMX3_VM_TOKEN", "").strip()
    return Wmx3CppSender(endpoint=endpoint, token=vm_token)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=float, default=3.0)
    args = parser.parse_args()
    try:
        host, port = probe_vm_connection(timeout=args.timeout)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Windows VM connection failed: {exc}\n")
    print(f"Windows VM TCP connected: {host}:{port}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
