# wmx3Api::IO::SetOutAnalogDataShortEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetOutAnalogDataShortEx
- SetOutAnalogDataShortEx
- WMX3APIFUNC SetOutAnalogDataShortEx(int addr, short analogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutAnalogDataShortEx ( int addr , short analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetOutAnalogDataShortEx ( int addr , short analogData )
```

Source: classwmx3_api_1_1_io.html#a4abe87b55bf04285d494433233a2471f

Set the value of output analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the output bytes to.

Remarks

This function sets two bytes of the output address space to the specified short type analog data value.

This function has a faster response time compared to SetOutAnalogDataShort .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
