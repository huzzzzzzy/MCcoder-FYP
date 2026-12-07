# wmx3Api::IO::GetInAnalogDataShortEx

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::IO

Aliases:
- wmx3Api::IO::GetInAnalogDataShortEx
- GetInAnalogDataShortEx
- WMX3APIFUNC GetInAnalogDataShortEx(int addr, short *pAnalogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInAnalogDataShortEx ( int addr , short * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetInAnalogDataShortEx ( int addr , short * pAnalogData )
```

Source: classwmx3_api_1_1_io.html#a4d6937333c4fdf088909f0e755ae140d

Get the value of input analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads two bytes of the input address space and returns the data as a short type analog data value.

This function has a faster response time compared to GetInAnalogDataShort .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

This function obtains the input data that was read by the engine during the most recent interrupt (communication cycle).

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
