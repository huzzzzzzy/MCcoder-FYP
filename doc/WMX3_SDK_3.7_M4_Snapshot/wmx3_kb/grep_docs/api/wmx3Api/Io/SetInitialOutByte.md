# wmx3Api::IO::SetInitialOutByte

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetInitialOutByte
- SetInitialOutByte
- WMX3APIFUNC SetInitialOutByte(int addr, unsigned char data, unsigned char enable);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetInitialOutByte ( int addr , unsigned char data , unsigned char enable )
```

## Documentation

```cpp
WMX3APIFUNC SetInitialOutByte ( int addr , unsigned char data , unsigned char enable )
```

Source: classwmx3_api_1_1_io.html#a34bb60eba503aa825dc3f67559bdf930

Set the initial value of an output byte that is applied when communication is started.

Parameters [in] addr The address of the byte to set. [in] data The value to set the byte to. [in] enable Set to 1 to enable the initial value of this output byte, and set to 0 to disable it. If the initial value is disabled, the output byte
will not be changed when communication is started.

Remarks

This function sets the initial value of an output byte. The initial value is the value that the output byte is set to whenever communication with the servo network is started using the StartCommunication API function.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
