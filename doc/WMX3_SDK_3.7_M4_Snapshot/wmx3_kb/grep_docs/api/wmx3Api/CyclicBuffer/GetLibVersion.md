# wmx3Api::CyclicBuffer::GetLibVersion

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CyclicBuffer
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBuffer::GetLibVersion
- GetLibVersion
- wmx3Api::CyclicBuffer
- static WMX3APIFUNC GetLibVersion(int *pMajorVersion, int *pMinorVersion, int *pRevisionVersion, int *pFixVersion);
- CyclicBuffer

## Signatures

```cpp
static WMX3APIFUNC GetLibVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion ) static
```

## Documentation

```cpp
static WMX3APIFUNC GetLibVersion ( int * pMajorVersion , int * pMinorVersion , int * pRevisionVersion , int * pFixVersion ) static
```

Source: classwmx3_api_1_1_cyclic_buffer.html#a5a4bf0cefa3c789f566711f64bd4bdfe

Get the version of the module library.

Parameters [out] pMajorVersion The major version number. [out] pMinorVersion The minor version number. [out] pRevisionVersion The revision version number. [out] pFixVersion The fix version number.

Remarks

This function is static, and may be called without declaring an instance of this class or creating a device.
