# wmx3Api::IO::GetInitialOutByte

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInitialOutByte
- GetInitialOutByte
- WMX3APIFUNC GetInitialOutByte(int addr, unsigned char *pData, unsigned char *pEnable);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInitialOutByte ( int addr , unsigned char * pData , unsigned char * pEnable )
```

## Documentation

```cpp
WMX3APIFUNC GetInitialOutByte ( int addr , unsigned char * pData , unsigned char * pEnable )
```

Source: classwmx3_api_1_1_io.html#ae0e53e54ac431852c1e78b180415b6b9

Get the initial value of an output byte that is applied when communication is started.

Parameters [in] addr The address of the byte to get. [out] pData A pointer to a unsigned char that will receive the data. [out] pEnable A pointer to a unsigned char that will contain 1 if the initial value is set for the specified output
byte, and 0 otherwise.

Remarks

This function gets the initial value of an output byte. The initial value is the value that the output byte is set to whenever communication with the servo network is started using the StartCommunication API function.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
