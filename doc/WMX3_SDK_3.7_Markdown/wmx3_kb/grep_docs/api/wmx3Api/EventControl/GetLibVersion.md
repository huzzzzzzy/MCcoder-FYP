# wmx3Api::EventControl::GetLibVersion

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::EventControl

Aliases:
- wmx3Api::EventControl::GetLibVersion
- GetLibVersion
- wmx3Api::EventControl
- static WMX3APIFUNC GetLibVersion(int *pMajorVersion, int *pMinorVersion, int *pRevisionVersion, int *pFixVersion);
- EventControl

## Signatures

```cpp
static WMX3APIFUNC GetLibVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion ) static
```

## Documentation

```cpp
static WMX3APIFUNC GetLibVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion ) static
```

Source: classwmx3_api_1_1_event_control.html#a5a4bf0cefa3c789f566711f64bd4bdfe

Get the version of the module library.

Parameters [out] pMajorVersion The major version number. [out] pMinorVersion The minor version number. [out] pRevisionVersion The revision version number. [out] pFixVersion The fix version number.

Remarks

This function is static, and may be called without declaring an instance of this class or creating a device.
