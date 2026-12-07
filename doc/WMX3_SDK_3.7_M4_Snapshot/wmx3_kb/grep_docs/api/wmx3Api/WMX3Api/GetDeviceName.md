# wmx3Api::WMX3Api::GetDeviceName

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetDeviceName
- GetDeviceName
- wmx3Api::WMX3Api
- WMX3APIFUNC GetDeviceName(char* nameBuf, unsigned int bufSize);
- WMX3Api
- WMX3APIFUNC GetDeviceName(wchar_t* nameBuf, unsigned int bufSize);

## Signatures

```cpp
WMX3APIFUNC GetDeviceName ( char * nameBuf , unsigned int bufSize )
```

```cpp
WMX3APIFUNC GetDeviceName ( wchar_t * nameBuf , unsigned int bufSize )
```

## Overload 1

```cpp
WMX3APIFUNC GetDeviceName ( char * nameBuf , unsigned int bufSize )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a7bd2edfbe1ce39090aa0151b8971efb5

Get the name of this device.

Parameters [out] nameBuf A char array that will contain the name of the device as a null-terminated string. The array must have space to store at least maxDeviceName characters. [in] bufSize The size of the char array passed to the nameBuf
argument.

Remarks

This function gets the name of the device calling this function. The name of the device can be set using the SetDeviceName function.

The default name of a device before calling the SetDeviceName function is blank.

## Overload 2

```cpp
WMX3APIFUNC GetDeviceName ( wchar_t * nameBuf , unsigned int bufSize )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a693d58ca7be0c33f0b0031727bd8f7ca

Get the name of this device.

Parameters [out] nameBuf A wchar_t array that will contain the name of the device as a null-terminated string. The array must have space to store at least maxDeviceName characters. [in] bufSize The size of the wchar_t array passed to the
nameBuf argument.

Remarks

This function is a variation of GetDeviceName that gets the device name as a wchar_t string instead of a char string. Use this function when using Unicode character sets.
