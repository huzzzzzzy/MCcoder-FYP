# wmx3Api::WMX3Api::GetIMDllVersion

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::WMX3Api

Aliases:
- wmx3Api::WMX3Api::GetIMDllVersion
- GetIMDllVersion
- static WMX3APIFUNC GetIMDllVersion(int *pVersion, int *pRevision);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
static WMX3APIFUNC GetIMDllVersion ( int * pVersion , int * pRevision ) static
```

## Documentation

```cpp
static WMX3APIFUNC GetIMDllVersion ( int * pVersion , int * pRevision ) static
```

Source: classwmx3_api_1_1_w_m_x3_api.html#aee9938bfa32acd1509d138ac20e5de92

Get the version of the IMDll.

Parameters [out] pVersion The version number. [out] pRevision The revision number.

Remarks

This function is static, and may be called without declaring an instance of this class or creating a device.
