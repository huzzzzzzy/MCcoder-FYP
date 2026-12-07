# wmx3Api::IO::SetOutAnalogDataUCharEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetOutAnalogDataUCharEx
- SetOutAnalogDataUCharEx
- WMX3APIFUNC SetOutAnalogDataUCharEx(int addr, unsigned char analogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutAnalogDataUCharEx ( int addr , unsigned char analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetOutAnalogDataUCharEx ( int addr , unsigned char analogData )
```

Source: classwmx3_api_1_1_io.html#ab9817f9d6c0215fb342acae35e25f86f

Set the value of output analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the output bytes to.

Remarks

This function sets one byte of the output address space to the specified unsigned char type analog data value.

This function has a faster response time compared to SetOutAnalogDataUChar .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
