# wmx3Api::WMX3Api::GetInterruptId

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetInterruptId
- GetInterruptId
- WMX3APIFUNC GetInterruptId(unsigned int* interruptId);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC GetInterruptId ( unsigned int * interruptId )
```

## Documentation

```cpp
WMX3APIFUNC GetInterruptId ( unsigned int * interruptId )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#aca8b0c3731751b2528491c6cc992ecd2

Get the interrupt (cyclic handler) associated with the calling device.

Parameters [out] interruptId A pointer to an unsigned int that will contain the interrupt associated with the calling device.

Remarks

This function obtains the ID of the interrupt (cyclic handler) associated with the calling device. This interrupt is set using the SetInterruptId function.
