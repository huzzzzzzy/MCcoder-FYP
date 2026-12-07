# wmx3Api::simuApi::Simu::GetLibVersion

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::GetLibVersion
- GetLibVersion
- wmx3Api::simuApi::Simu

## Signatures

```cpp
static SIMUAPIFUNC GetLibVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion ) static
```

## Documentation

```cpp
static SIMUAPIFUNC GetLibVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion ) static
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#ae4bc8345f4578f53b7c7b9f4da95409c

Get the library version information of current using SimuApi.lib.

Parameters [out] pMajorVersion The major version number. [out] pMinorVersion The minor version number. [out] pRevisionVersion The revision version number. [out] pFixVersion The fix version number.

Remarks This function is used to retrieve the version information of the library used to compile the application. This function is static, and may be called without declaring an instance of the Simu class or creating a device. The function
GetVersion is used to retrieve the version information of the loaded SimuPlatform.rtdll, which could be different from the library. The version of the SimuPlatform.rtdll is determined by the rtdll file that is loaded by WMX3Engine.
