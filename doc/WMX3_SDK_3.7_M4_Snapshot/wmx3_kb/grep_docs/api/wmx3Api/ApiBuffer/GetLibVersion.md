# wmx3Api::ApiBuffer::GetLibVersion

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBuffer::GetLibVersion
- GetLibVersion
- wmx3Api::ApiBuffer
- static WMX3APIFUNC GetLibVersion(int *pMajorVersion, int *pMinorVersion, int *pRevisionVersion, int *pFixVersion);
- ApiBuffer

## Signatures

```cpp
static WMX3APIFUNC GetLibVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion ) static
```

## Documentation

```cpp
static WMX3APIFUNC GetLibVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion ) static
```

Source: classwmx3_api_1_1_api_buffer.html#a5a4bf0cefa3c789f566711f64bd4bdfe

Get the version of the module library.

Parameters [out] pMajorVersion The major version number. [out] pMinorVersion The minor version number. [out] pRevisionVersion The revision version number. [out] pFixVersion The fix version number.

Remarks

This function is static, and may be called without declaring an instance of this class or creating a device.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
