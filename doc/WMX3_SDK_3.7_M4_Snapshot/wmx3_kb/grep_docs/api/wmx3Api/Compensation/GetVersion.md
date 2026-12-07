# wmx3Api::Compensation::GetVersion

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Compensation
Manual version: 3.6u1

Aliases:
- wmx3Api::Compensation::GetVersion
- GetVersion
- wmx3Api::Compensation
- WMX3APIFUNC GetVersion(int *pMajorVersion, int *pMinorVersion, int *pRevisionVersion, int *pFixVersion);
- Compensation

## Signatures

```cpp
WMX3APIFUNC GetVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion )
```

## Documentation

```cpp
WMX3APIFUNC GetVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion )
```

Source: classwmx3_api_1_1_compensation.html#acb5474788c8d9baf27c0625da7373015

Get the version of the module rtdll.

Parameters [out] pMajorVersion The major version number. [out] pMinorVersion The minor version number. [out] pRevisionVersion The revision version number. [out] pFixVersion The fix version number.
