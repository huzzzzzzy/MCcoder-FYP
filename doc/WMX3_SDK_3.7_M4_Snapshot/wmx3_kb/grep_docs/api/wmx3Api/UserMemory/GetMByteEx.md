# wmx3Api::UserMemory::GetMByteEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetMByteEx
- GetMByteEx
- WMX3APIFUNC GetMByteEx(unsigned int addr, unsigned char *pData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMByteEx ( unsigned int addr , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetMByteEx ( unsigned int addr , unsigned char * pData )
```

Source: classwmx3_api_1_1_user_memory.html#a58b0bd1ba0b07e73af8c3901ad36999e

Get the value of a user memory byte.

Parameters [in] addr The address of the byte to get. [out] pData A pointer to a unsigned char that will receive the data.

Remarks

This function has a faster response time compared to GetMByte .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
