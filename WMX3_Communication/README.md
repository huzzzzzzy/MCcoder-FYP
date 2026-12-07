# Windows VM Receiver

The evaluation host runs macOS or Linux. The Windows VM needs the receiver script, Python 3.10 or newer, WMX3 3.7, and MSVC. The receiver uses only the Python standard library.

## Installation and Environment Check

1. Copy the [receiver script](wmx3_cpp_receiver.py) and the [SDK 3.7 installer](../doc/20260910_WMX3_v3.7u0.1_Win_64bit.zip) to the Windows VM.
2. Install the SDK and its required components in the VM, then start the WMX3 engine for the experiment. Use the folder containing `Include` and `Lib` as the SDK installation root.
3. Install Visual Studio 2022 or Build Tools with the **Desktop development with C++** workload, including the MSVC x64 tools and Windows SDK.
4. Open PowerShell in the script directory and run the check below. Set `$Sdk` to your installation path.

```powershell
$Sdk = 'C:\Program Files\SoftServo\WMX3'
py -3 wmx3_cpp_receiver.py --wmx3-root "$Sdk" --arch x64 --check-only
```

The check lists the SDK headers, link libraries, and runtime libraries, then verifies the MSVC environment. If automatic detection fails, use `--vcvars` to specify Visual Studio's `vcvars64.bat`.

## Start and Connect

Generate and save a random shared token, then use it for both the Windows receiver and the evaluation host's `.env`. Run these commands in the VM and leave the window open.

```powershell
$Token = Read-Host 'WMX3 receiver token'
py -3 wmx3_cpp_receiver.py --host 0.0.0.0 --port 7788 --wmx3-root "$Sdk" --arch x64 --run-root "$PWD/wmx3_runs" --token "$Token"
```

Use `ipconfig` to find the VM's IP address. In Windows Firewall, allow TCP port 7788 only from the private network used by the evaluation host. The receiver compiles and executes submitted C++ programs, so run it in a dedicated test VM.

Configure `.env` in the FYP package root on the evaluation host, then run these commands from the activated Python environment. The first command checks TCP connectivity. The second runs Task 1 and saves the evaluation results. The Windows receiver saves its records in the directory set by `--run-root`.

```sh
python -m experiment.shared.userlib.wmx3_local_vm
python eval_test.py --agent m2 --start-id 1 --end-id 1 --sample-size 0
```

[Configuration template](../.env.example) · [FYP evaluation guide](../README.md)
