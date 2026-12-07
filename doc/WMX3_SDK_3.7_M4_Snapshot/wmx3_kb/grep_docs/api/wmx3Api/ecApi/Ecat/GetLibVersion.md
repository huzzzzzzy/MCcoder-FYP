# wmx3Api::ecApi::Ecat::GetLibVersion

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::Ecat
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::Ecat::GetLibVersion
- GetLibVersion
- wmx3Api::ecApi::Ecat
- static ECAPIFUNC GetLibVersion(int *pMajorVersion, int *pMinorVersion, int *pRevisionVersion, int *pFixVersion)

## Signatures

```cpp
static ECAPIFUNC GetLibVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion ) static
```

## Documentation

```cpp
static ECAPIFUNC GetLibVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion ) static
```

Source: classwmx3_api_1_1ec_api_1_1_ecat.html#af3ced7cfc84f853721f704f9bd08be4c

Get the library version information of EcApi.lib.

Parameters [out] pMajorVersion The major version number. [out] pMinorVersion The minor version number. [out] pRevisionVersion The revision version number. [out] pFixVersion The fix version number.

Remarks

This function is used to retrieve the version information of the library used to compile the application. This function is static, and may be called without declaring an instance of the Ecat class or creating a device. The function
GetVersion is used to retrieve the version information of the loaded EcPlatform.rtdll, which could be different from the library. The version of the EcPlatform.rtdll is determined by the rtdll file that is loaded by WMX3Engine.
