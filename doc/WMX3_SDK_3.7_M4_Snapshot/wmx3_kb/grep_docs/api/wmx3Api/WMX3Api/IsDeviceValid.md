# wmx3Api::WMX3Api::IsDeviceValid

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::IsDeviceValid
- IsDeviceValid
- bool IsDeviceValid();
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
bool IsDeviceValid ( )
```

## Documentation

```cpp
bool IsDeviceValid ( )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a34ea4027f0c49ec21d6c40544c3a4cb2

Return TRUE if this class object has access to a device, and FALSE otherwise. A device is required to execute most functions in this class. If this function returns FALSE, a device can be created by calling the CreateDevice function.
