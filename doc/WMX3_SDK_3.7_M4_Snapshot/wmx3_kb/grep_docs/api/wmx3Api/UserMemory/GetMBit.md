# wmx3Api::UserMemory::GetMBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetMBit
- GetMBit
- WMX3APIFUNC GetMBit(unsigned int addr, unsigned int bit, unsigned char *pData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMBit ( unsigned int addr , unsigned int bit , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetMBit ( unsigned int addr , unsigned int bit , unsigned char * pData )
```

Source: classwmx3_api_1_1_user_memory.html#aa3892ce92b77f5ea7e787a3046ad2fcb

Get the value of a user memory bit.

Parameters [in] addr The byte address of the bit to get. [in] bit The bit address of the bit to get. [out] pData A pointer to a unsigned char that will receive the data.
