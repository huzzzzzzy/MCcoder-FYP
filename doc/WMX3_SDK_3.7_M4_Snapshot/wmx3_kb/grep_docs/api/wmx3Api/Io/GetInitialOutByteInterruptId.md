# wmx3Api::IO::GetInitialOutByteInterruptId

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInitialOutByteInterruptId
- GetInitialOutByteInterruptId
- WMX3APIFUNC GetInitialOutByteInterruptId(int addr, unsigned char *pInterruptId);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInitialOutByteInterruptId ( int addr , unsigned char * pInterruptId )
```

## Documentation

```cpp
WMX3APIFUNC GetInitialOutByteInterruptId ( int addr , unsigned char * pInterruptId )
```

Source: classwmx3_api_1_1_io.html#a23400131a0b668558266135b6e367d0e

Get the ID of the interrupt (cyclic handler) that will set the initial value of the specified output byte.

Parameters [in] addr The address of the output byte to check. [out] pInterruptId A pointer to an unsigned char that will contain the ID of the interrupt that will set the initial value of the specified output byte.

Remarks

This function gets the ID of the interrupt (cyclic handler) that will set the initial value of the specified output byte. The specified output byte will be set to the configured value (if any) when communication is started for this
interrupt.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
