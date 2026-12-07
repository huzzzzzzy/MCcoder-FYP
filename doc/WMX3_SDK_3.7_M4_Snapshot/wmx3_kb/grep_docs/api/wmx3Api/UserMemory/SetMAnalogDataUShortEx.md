# wmx3Api::UserMemory::SetMAnalogDataUShortEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMAnalogDataUShortEx
- SetMAnalogDataUShortEx
- WMX3APIFUNC SetMAnalogDataUShortEx(int addr, unsigned short analogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMAnalogDataUShortEx ( int addr , unsigned short analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetMAnalogDataUShortEx ( int addr , unsigned short analogData )
```

Source: classwmx3_api_1_1_user_memory.html#a5e2f47ec50b924b6b92511c27bc96fc0

Set the value of user memory analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the user memory bytes to.

Remarks

This function sets two bytes of the user memory address space to the specified unsigned short type analog data value.

This function has a faster response time compared to SetMAnalogDataUShort .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
