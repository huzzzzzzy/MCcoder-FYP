# wmx3Api::ecApi::Ecat::GetVersion

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::GetVersion
- GetVersion
- wmx3Api::ecApi::Ecat
- ECAPIFUNC GetVersion(int *pMajorVersion, int *pMinorVersion, int *pRevisionVersion, int *pFixVersion)

## Signatures

```cpp
ECAPIFUNC GetVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion )
```

## Documentation

```cpp
ECAPIFUNC GetVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion )
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#aa6dd413b77a34c6e7556ea5b26578df5

Get the version of the module rtdll.

Parameters [out] pMajorVersion The major version number. [out] pMinorVersion The minor version number. [out] pRevisionVersion The revision version number. [out] pFixVersion The fix version number.
