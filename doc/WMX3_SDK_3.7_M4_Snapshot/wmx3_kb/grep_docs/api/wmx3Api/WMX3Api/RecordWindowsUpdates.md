# wmx3Api::WMX3Api::RecordWindowsUpdates

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::RecordWindowsUpdates
- RecordWindowsUpdates
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC RecordWindowsUpdates ( unsigned int waitTimeMilliseconds = 0 )
```

## Documentation

```cpp
WMX3APIFUNC RecordWindowsUpdates ( unsigned int waitTimeMilliseconds = 0 )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#ae064dd748076c2ecf819a589b0d099f0

Record a list of installed Windows Updates to file.

Parameters [in] waitTimeMilliseconds An optional parameter that is used to specify the maximum amount of time that this function can block before returning. If this parameter is not specified, there is no limit to the amount of time that
this function can block.

Remarks

This function records to file a list of Windows Updates that are currently installed to the system.

This function can be used in conjunction with the CompareWindowsUpdates function to detect changes to the Windows Updates that are installed to the system.

The file that is created by this function is stored in the C:\ProgramData\SoftServo\WMX3 directory with the file name InstalledWindowsUpdates.dat .

This function will overwrite the existing file if there is any.

This function can execute without a device (this function can be called before calling CreateDevice ).
