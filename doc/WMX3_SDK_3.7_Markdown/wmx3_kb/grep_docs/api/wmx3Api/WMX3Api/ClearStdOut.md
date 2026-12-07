# wmx3Api::WMX3Api::ClearStdOut

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::WMX3Api

Aliases:
- wmx3Api::WMX3Api::ClearStdOut
- ClearStdOut
- static WMX3APIFUNC ClearStdOut();
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
static WMX3APIFUNC ClearStdOut ( ) static
```

## Documentation

```cpp
static WMX3APIFUNC ClearStdOut ( ) static
```

Source: classwmx3_api_1_1_w_m_x3_api.html#adc9a4ea753d4064baad316f7e998d60a

Clear the string stored in the WMX3 engine message output buffer.

Remarks

This function clears the string stored in the WMX3 engine message output buffer. If this function is used, resources are reserved in the WMX3 engine, and it is necessary to release the resources by calling the ReleaseStdOut function before
the program ends.
