# wmx3Api::WMX3Api::GetAllDevices

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetAllDevices
- GetAllDevices
- wmx3Api::WMX3Api
- WMX3APIFUNC GetAllDevices(DevicesInfoA* devices);
- WMX3Api
- WMX3APIFUNC GetAllDevices(DevicesInfoW* devices);

## Signatures

```cpp
WMX3APIFUNC GetAllDevices ( DevicesInfoA * devices )
```

```cpp
WMX3APIFUNC GetAllDevices ( DevicesInfoW * devices )
```

## Overload 1

```cpp
WMX3APIFUNC GetAllDevices ( DevicesInfoA * devices )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a5e3f21221e76f488c185d88179aeb135

Obtain information of all existing devices.

Parameters [out] devices A pointer to a DevicesInfoA object that will contain the information of all existing devices.

Remarks

This function obtains the information of all existing devices. This includes the number of currently existing devices and the ID and name of each device.

This function can be used to verify that all other devices have closed.

## Overload 2

```cpp
WMX3APIFUNC GetAllDevices ( DevicesInfoW * devices )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a85fdb6757148f1d1d4c7d5d34020d4bb

Obtain information of all existing devices.

Parameters [out] devices A pointer to a DevicesInfoW object that will contain the information of all existing devices.

Remarks

This function is a variation of GetAllDevices that obtains certain device information as wchar_t strings instead of char strings. Use this function when using Unicode character sets.
