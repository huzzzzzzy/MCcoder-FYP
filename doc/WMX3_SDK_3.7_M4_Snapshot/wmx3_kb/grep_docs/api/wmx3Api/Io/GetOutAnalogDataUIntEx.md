# wmx3Api::IO::GetOutAnalogDataUIntEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetOutAnalogDataUIntEx
- GetOutAnalogDataUIntEx
- WMX3APIFUNC GetOutAnalogDataUIntEx(int addr, unsigned int *pAnalogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetOutAnalogDataUIntEx ( int addr , unsigned int * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetOutAnalogDataUIntEx ( int addr , unsigned int * pAnalogData )
```

Source: classwmx3_api_1_1_io.html#a9b6d8967748befc6cb35eccd34d5e9d7

Get the value of output analog data spanning four bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads four bytes of the output address space and returns the data as an unsigned int type analog data value.

This function has a faster response time compared to GetOutAnalogDataUInt .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
