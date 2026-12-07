# wmx3Api::UserMemory::GetMBytesEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetMBytesEx
- GetMBytesEx
- WMX3APIFUNC GetMBytesEx(unsigned int addr, unsigned int size, unsigned char *pData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMBytesEx ( unsigned int addr , unsigned int size , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetMBytesEx ( unsigned int addr , unsigned int size , unsigned char * pData )
```

Source: classwmx3_api_1_1_user_memory.html#a5ee7e576d9f4c8d925d900a63ec41f18

Get the value of multiple user memory bytes.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to get. [out] pData A pointer to a unsigned char array that will receive the data. The size of the array must be greater than or equal to the size
parameter.

Remarks

This function has a faster response time compared to GetMBytes .

Unlike the GetMBytes function, the size of the read data can be greater than maxUserMemoryReadWriteBytes .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
