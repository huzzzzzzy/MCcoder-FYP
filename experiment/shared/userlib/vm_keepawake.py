"""Temporary Mac/UTM Windows sleep inhibition with an expiring guest lease."""
from contextlib import contextmanager, suppress
import base64
import json
from pathlib import Path
import subprocess
import threading
import time
import uuid

UTM = Path('/Applications/UTM.app/Contents/MacOS/utmctl')
VM = 'Windows'


def guest(*args, input=None):
    return subprocess.run([str(UTM), *args], input=input, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, timeout=15, check=True).stdout


@contextmanager
def keep_vm_awake(status):
    """No permanent settings; guest request expires within 180 s if host dies."""
    identifier = uuid.uuid4().hex
    lease = rf'C:\Windows\Temp\MCCoder_lease_{identifier}.json'
    marker = rf'C:\Windows\Temp\MCCoder_awake_{identifier}.json'
    stopped = threading.Event()
    sequence = 0
    host = thread = None

    def renew(active=True):
        nonlocal sequence
        sequence += 1
        guest('file', 'push', VM, lease,
              input=json.dumps({'sequence':sequence, 'active':active}).encode())

    def heartbeat():
        while not stopped.wait(30):
            try:
                renew()
                status['heartbeat_error_type'] = None
            except Exception as exc:
                status['heartbeat_error_type'] = type(exc).__name__

    script = r'''
$ErrorActionPreference = 'Stop'
Add-Type -Namespace MCCoder -Name PowerState -MemberDefinition '[System.Runtime.InteropServices.DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint flags);'
$lease = '__LEASE__'
$marker = '__MARKER__'
$previous = [MCCoder.PowerState]::SetThreadExecutionState([uint32]2147483649)
if ($previous -eq 0) { throw 'SetThreadExecutionState failed' }
$clock = [System.Diagnostics.Stopwatch]::StartNew()
$lastSequence = -1
$lastRefresh = 0
try {
    [System.IO.File]::WriteAllText($marker, (@{active=$true; pid=$PID; lease_seconds=180} | ConvertTo-Json -Compress))
    while ($clock.Elapsed.TotalSeconds - $lastRefresh -lt 180) {
        try {
            $state = [System.IO.File]::ReadAllText($lease) | ConvertFrom-Json
            if (-not $state.active) { break }
            if ($state.sequence -ne $lastSequence) {
                $lastSequence = $state.sequence
                $lastRefresh = $clock.Elapsed.TotalSeconds
            }
        } catch { }
        Start-Sleep -Seconds 2
    }
} finally {
    [MCCoder.PowerState]::SetThreadExecutionState([uint32]2147483648) | Out-Null
    [System.IO.File]::WriteAllText($marker, (@{active=$false; pid=$PID; lease_seconds=180} | ConvertTo-Json -Compress))
}
'''.replace('__LEASE__', lease).replace('__MARKER__', marker)
    status.update(guest='Windows', mechanism='SetThreadExecutionState + expiring lease',
                  permanent_power_settings_changed=False, guest_active=False, host_active=False,
                  lease_path=lease, marker_path=marker, heartbeat_error_type=None)
    try:
        renew()
        encoded = base64.b64encode(script.encode('utf-16-le')).decode()
        launch = ("Start-Process -WindowStyle Hidden -FilePath "
                  "'C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe' "
                  "-ArgumentList @('-NoProfile','-NonInteractive','-WindowStyle','Hidden','-EncodedCommand','"
                  + encoded + "')")
        launcher = base64.b64encode(launch.encode('utf-16-le')).decode()
        guest('exec', VM, '--cmd', r'C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe',
              '-NoProfile', '-NonInteractive', '-WindowStyle', 'Hidden', '-EncodedCommand', launcher)
        for _ in range(20):
            try:
                value = json.loads(guest('file', 'pull', VM, marker).decode('utf-8-sig'))
                if value.get('active') is True:
                    status.update(guest_active=True, guest_pid=value['pid'])
                    break
            except Exception:
                pass
            time.sleep(.5)
        if not status['guest_active']:
            raise RuntimeError('Windows sleep inhibition was not verified; no model calls may start')
        host = subprocess.Popen(['/usr/bin/caffeinate', '-i', '-w', str(__import__('os').getpid())],
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        status.update(host_active=True, host_pid=host.pid)
        thread = threading.Thread(target=heartbeat, daemon=True)
        thread.start()
        yield status
    finally:
        stopped.set()
        if thread is not None:
            thread.join(timeout=16)
        with suppress(Exception):
            renew(active=False)
        if host is not None:
            host.terminate()
            with suppress(subprocess.TimeoutExpired):
                host.wait(timeout=3)
        status['host_active'] = False
        for _ in range(6):
            try:
                value = json.loads(guest('file', 'pull', VM, marker).decode('utf-8-sig'))
                if value.get('active') is False:
                    status['guest_active'] = False
                    break
            except Exception:
                break
            time.sleep(.5)
        status['release_verified'] = status['guest_active'] is False
