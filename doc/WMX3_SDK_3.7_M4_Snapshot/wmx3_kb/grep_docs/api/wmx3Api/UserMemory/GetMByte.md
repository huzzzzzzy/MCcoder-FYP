# wmx3Api::UserMemory::GetMByte

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetMByte
- GetMByte
- WMX3APIFUNC GetMByte(unsigned int addr, unsigned char *pData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMByte ( unsigned int addr , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetMByte ( unsigned int addr , unsigned char * pData )
```

Source: classwmx3_api_1_1_user_memory.html#aba76c69068bea9e83f62e7d51b90d13d

Get the value of a user memory byte.

Parameters [in] addr The address of the byte to get. [out] pData A pointer to a unsigned char that will receive the data.
