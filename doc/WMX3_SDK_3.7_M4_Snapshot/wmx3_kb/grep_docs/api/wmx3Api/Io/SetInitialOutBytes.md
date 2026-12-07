# wmx3Api::IO::SetInitialOutBytes

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetInitialOutBytes
- SetInitialOutBytes
- WMX3APIFUNC SetInitialOutBytes(int addr, int size, unsigned char *pData, unsigned char *pEnable);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetInitialOutBytes ( int addr , int size , unsigned char * pData , unsigned char * pEnable )
```

## Documentation

```cpp
WMX3APIFUNC SetInitialOutBytes ( int addr , int size , unsigned char * pData , unsigned char * pEnable )
```

Source: classwmx3_api_1_1_io.html#ac941e39fb992cc182de6103a9a53f5bd

Set the initial values of multiple output bytes that are applied when communication is started.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to set. [in] pData A pointer to an unsigned char array that contains the values to set the bytes to. The size of the array must be greater than or equal
to the size parameter. [in] pEnable A pointer to an unsigned char array that is used to enable or disable the initial value of each output byte. Set to 1 to enable the initial value of the corresponding output byte, and set to 0 to disable
it. If the initial value is disabled, the output byte will not be changed when communication is started. The size of the array must be greater than or equal to the size parameter.

Remarks

This function sets the initial values of multiple output bytes. The initial values are the values that the output bytes are set to whenever communication with the servo network is started using the StartCommunication API function.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
