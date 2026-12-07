# wmx3Api::IO::GetInAnalogDataUCharEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInAnalogDataUCharEx
- GetInAnalogDataUCharEx
- WMX3APIFUNC GetInAnalogDataUCharEx(int addr, unsigned char *pAnalogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInAnalogDataUCharEx ( int addr , unsigned char * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetInAnalogDataUCharEx ( int addr , unsigned char * pAnalogData )
```

Source: classwmx3_api_1_1_io.html#af3ce1b383a2d8be3c435ee067ddc3ea3

Get the value of input analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads one byte of the input address space and returns the data as an unsigned char type analog data value.

This function has a faster response time compared to GetInAnalogDataUChar .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

This function obtains the input data that was read by the engine during the most recent interrupt (communication cycle).

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
