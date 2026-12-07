# wmx3Api::WMX3Api::GetDeviceID

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetDeviceID
- GetDeviceID
- WMX3APIFUNC GetDeviceID(int *id);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC GetDeviceID ( int * id )
```

## Documentation

```cpp
WMX3APIFUNC GetDeviceID ( int * id )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#aa7b66600923d8e034f82fe9260e21d83

Get the device ID number of the device.

Parameters [out] id A pointer to an int that will contain the ID number of the device.

Remarks

This function returns the device ID number of the device.

All running devices will have unique device ID numbers.

Device ID numbers of devices that have been closed with CloseDevice are freed, and may be assigned to devices later created by CreateDevice .
