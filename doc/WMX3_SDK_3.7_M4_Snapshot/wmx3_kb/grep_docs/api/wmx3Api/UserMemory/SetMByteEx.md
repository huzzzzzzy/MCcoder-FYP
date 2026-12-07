# wmx3Api::UserMemory::SetMByteEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMByteEx
- SetMByteEx
- WMX3APIFUNC SetMByteEx(unsigned int addr, unsigned char data);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMByteEx ( unsigned int addr , unsigned char data )
```

## Documentation

```cpp
WMX3APIFUNC SetMByteEx ( unsigned int addr , unsigned char data )
```

Source: classwmx3_api_1_1_user_memory.html#a7f5400c2f91aa215798524926ef37a65

Set the value of a user memory byte.

Parameters [in] addr The address of the byte to set. [in] data The value to set the byte to.

Remarks

This function has a faster response time compared to SetMByte .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
