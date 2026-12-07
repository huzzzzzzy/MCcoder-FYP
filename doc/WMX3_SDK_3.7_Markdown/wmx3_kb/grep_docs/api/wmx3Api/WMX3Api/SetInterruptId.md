# wmx3Api::WMX3Api::SetInterruptId

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::WMX3Api

Aliases:
- wmx3Api::WMX3Api::SetInterruptId
- SetInterruptId
- WMX3APIFUNC SetInterruptId(unsigned int interruptId);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC SetInterruptId ( unsigned int interruptId )
```

## Documentation

```cpp
WMX3APIFUNC SetInterruptId ( unsigned int interruptId )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a1d3fe8c9dce3e82d13ed223f9bf3fc32

Set the interrupt (cyclic handler) associated with the calling device.

Parameters [in] interruptId The interrupt to associate with the calling device.

Remarks

This function sets the interrupt (cyclic handler) to associate with the calling device.

After calling the CreateDevice function to create a device, that device can be associated to a particular interrupt by calling this function. A few functions are affected by the interrupt associated with the calling device. Other than these
functions, the interrupt associated with the calling device has no effect on the operation of the device. See Functions Calls affected by Interrupts for additional information.

A newly created device is by default associated with interrupt 0.

The interrupt ID must be at least 0 and less than maxInterrupts .
