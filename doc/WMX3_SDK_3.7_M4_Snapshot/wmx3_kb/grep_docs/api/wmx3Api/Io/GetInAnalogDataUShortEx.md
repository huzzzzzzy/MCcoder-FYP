# wmx3Api::IO::GetInAnalogDataUShortEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInAnalogDataUShortEx
- GetInAnalogDataUShortEx
- WMX3APIFUNC GetInAnalogDataUShortEx(int addr, unsigned short *pAnalogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInAnalogDataUShortEx ( int addr , unsigned short * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetInAnalogDataUShortEx ( int addr , unsigned short * pAnalogData )
```

Source: classwmx3_api_1_1_io.html#a24876841513b03ff28e6e9a0404155fb

Get the value of input analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads two bytes of the input address space and returns the data as an unsigned short type analog data value.

This function has a faster response time compared to GetInAnalogDataUShort .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

This function obtains the input data that was read by the engine during the most recent interrupt (communication cycle).

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
