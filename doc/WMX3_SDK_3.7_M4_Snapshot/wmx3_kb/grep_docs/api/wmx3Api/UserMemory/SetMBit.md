# wmx3Api::UserMemory::SetMBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMBit
- SetMBit
- wmx3Api::UserMemory
- WMX3APIFUNC SetMBit(unsigned int addr, unsigned int bit, unsigned char data);
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMBit ( unsigned int addr , unsigned int bit , unsigned char data )
```

## Documentation

```cpp
WMX3APIFUNC SetMBit ( unsigned int addr , unsigned int bit , unsigned char data )
```

Source: classwmx3_api_1_1_user_memory.html#a2f46f514962113bdfcaacb1e2d287590

Set the value of a user memory bit.

Parameters [in] addr The byte address of the bit to set. [in] bit The bit address of the bit to set. [in] data The value to set the bit to.
