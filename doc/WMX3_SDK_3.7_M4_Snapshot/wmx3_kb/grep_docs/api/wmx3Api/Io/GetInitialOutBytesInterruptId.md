# wmx3Api::IO::GetInitialOutBytesInterruptId

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInitialOutBytesInterruptId
- GetInitialOutBytesInterruptId
- WMX3APIFUNC GetInitialOutBytesInterruptId(int addr, int size, unsigned char *pInterruptId);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInitialOutBytesInterruptId ( int addr , int size , unsigned char * pInterruptId )
```

## Documentation

```cpp
WMX3APIFUNC GetInitialOutBytesInterruptId ( int addr , int size , unsigned char * pInterruptId )
```

Source: classwmx3_api_1_1_io.html#a3b63fdf7ffa5064ef538b7b21f05551f

Get the IDs of the interrupts (cyclic handlers) that will set the initial values of the specified output bytes.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to check. [out] pInterruptId A pointer to an unsigned char array. Each index will contain the ID of the interrupt that will set the initial value of the
specified output byte.

Remarks

This function gets the IDs of the interrupts (cyclic handlers) that will set the initial values of the specified output bytes. Each specified output byte will be set to the configured value (if any) when communication is started for the
associated interrupt.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
