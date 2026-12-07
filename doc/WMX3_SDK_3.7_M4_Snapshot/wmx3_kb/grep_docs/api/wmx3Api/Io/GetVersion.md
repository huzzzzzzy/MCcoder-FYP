# wmx3Api::IO::GetVersion

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetVersion
- GetVersion
- wmx3Api::IO
- WMX3APIFUNC GetVersion(int *pMajorVersion, int *pMinorVersion, int *pRevisionVersion, int *pFixVersion);
- IO

## Signatures

```cpp
WMX3APIFUNC GetVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion )
```

## Documentation

```cpp
WMX3APIFUNC GetVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion )
```

Source: classwmx3_api_1_1_io.html#acb5474788c8d9baf27c0625da7373015

Get the version of the module rtdll.

Parameters [out] pMajorVersion The major version number. [out] pMinorVersion The minor version number. [out] pRevisionVersion The revision version number. [out] pFixVersion The fix version number.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
