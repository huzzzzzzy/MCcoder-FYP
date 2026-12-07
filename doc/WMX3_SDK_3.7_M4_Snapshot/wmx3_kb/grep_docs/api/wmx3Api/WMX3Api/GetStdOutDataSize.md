# wmx3Api::WMX3Api::GetStdOutDataSize

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetStdOutDataSize
- GetStdOutDataSize
- static WMX3APIFUNC GetStdOutDataSize();
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
static WMX3APIFUNC GetStdOutDataSize ( ) static
```

## Documentation

```cpp
static WMX3APIFUNC GetStdOutDataSize ( ) static
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a3379fe59655d07bf6b9f4a253b74f97d

Get the size of the string stored in the WMX3 engine message output buffer.

Remarks

This function gets the size of the string stored in the WMX3 engine message output buffer. If this function is used, resources are reserved in the WMX3 engine, and it is necessary to release the resources by calling the ReleaseStdOut
function before the program ends.
