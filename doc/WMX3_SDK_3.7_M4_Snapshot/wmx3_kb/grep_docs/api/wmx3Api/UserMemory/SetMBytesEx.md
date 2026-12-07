# wmx3Api::UserMemory::SetMBytesEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMBytesEx
- SetMBytesEx
- WMX3APIFUNC SetMBytesEx(unsigned int addr, unsigned int size, unsigned char *pData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMBytesEx ( unsigned int addr , unsigned int size , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC SetMBytesEx ( unsigned int addr , unsigned int size , unsigned char * pData )
```

Source: classwmx3_api_1_1_user_memory.html#ae246508ee092772c8696868a22c58076

Set the value of multiple user memory bytes.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to set. [in] pData A pointer to a unsigned char array that contains the values to set the bytes to. The size of the array must be greater than or equal to
the size parameter.

Remarks

This function has a faster response time compared to SetMBytes .

Unlike the SetMBytes function, the size of the written data can be greater than maxUserMemoryReadWriteBytes .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
