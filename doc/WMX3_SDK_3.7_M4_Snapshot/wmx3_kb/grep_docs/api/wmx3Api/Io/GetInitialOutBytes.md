# wmx3Api::IO::GetInitialOutBytes

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::GetInitialOutBytes
- GetInitialOutBytes
- WMX3APIFUNC GetInitialOutBytes(int addr, int size, unsigned char *pData, unsigned char *pEnable);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC GetInitialOutBytes ( int addr , int size , unsigned char * pData , unsigned char * pEnable )
```

## Documentation

```cpp
WMX3APIFUNC GetInitialOutBytes ( int addr , int size , unsigned char * pData , unsigned char * pEnable )
```

Source: classwmx3_api_1_1_io.html#a7b15b7a780b4ea6dbedf5a6d01636a45

Get the initial values of multiple output bytes that are applied when communication is started.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to get. [out] pData A pointer to a unsigned char array that will receive the data. The size of the array must be greater than or equal to the size
parameter. [out] pEnable A pointer to a unsigned char array. Each index will contain 1 if the initial value is set for the output byte corresponding to that index, and 0 otherwise. The size of the array must be greater than or equal to the
size parameter.

Remarks

This function gets the initial values of multiple output bytes. The initial values are the values that the output bytes are set to whenever communication with the servo network is started using the StartCommunication API function.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
