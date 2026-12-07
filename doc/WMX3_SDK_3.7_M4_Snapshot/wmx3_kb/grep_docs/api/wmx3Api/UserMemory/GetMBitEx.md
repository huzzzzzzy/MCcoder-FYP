# wmx3Api::UserMemory::GetMBitEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetMBitEx
- GetMBitEx
- WMX3APIFUNC GetMBitEx(unsigned int addr, unsigned int bit, unsigned char *pData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMBitEx ( unsigned int addr , unsigned int bit , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC GetMBitEx ( unsigned int addr , unsigned int bit , unsigned char * pData )
```

Source: classwmx3_api_1_1_user_memory.html#af1fd910ffc14fb1222262917b2e17de6

Get the value of a user memory bit.

Parameters [in] addr The byte address of the bit to get. [in] bit The bit address of the bit to get. [out] pData A pointer to a unsigned char that will receive the data.

Remarks

This function has a faster response time compared to GetMBit .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
