# wmx3Api::WMX3Api::ReleaseStdOut

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::ReleaseStdOut
- ReleaseStdOut
- static WMX3APIFUNC ReleaseStdOut();
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
static WMX3APIFUNC ReleaseStdOut ( ) static
```

## Documentation

```cpp
static WMX3APIFUNC ReleaseStdOut ( ) static
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a9f6509af60bbe1728b8e1852734e7946

Release resources related to the WMX3 engine message output buffer.

Remarks

This function releases resources opened by the WMX3 engine when any of the following functions is called.

GetStdOutStr GetStdOutDataSize ClearStdOut

If any of the above functions is called, this function must be called before the program ends to release resources.
