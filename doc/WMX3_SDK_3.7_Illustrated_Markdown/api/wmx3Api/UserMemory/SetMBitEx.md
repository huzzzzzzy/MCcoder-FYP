# wmx3Api::UserMemory::SetMBitEx

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::UserMemory

Aliases:
- wmx3Api::UserMemory::SetMBitEx
- SetMBitEx
- WMX3APIFUNC SetMBitEx(unsigned int addr, unsigned int bit, unsigned char data);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMBitEx ( unsigned int addr , unsigned int bit , unsigned char data )
```

## Documentation

```cpp
WMX3APIFUNC SetMBitEx ( unsigned int addr , unsigned int bit , unsigned char data )
```

Source: classwmx3_api_1_1_user_memory.html#adf1d4193a05e0fa23bf1a637b775091f

Set the value of a user memory bit.

Parameters [in] addr The byte address of the bit to set. [in] bit The bit address of the bit to set. [in] data The value to set the bit to.

Remarks

This function has a faster response time compared to SetMBit .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
