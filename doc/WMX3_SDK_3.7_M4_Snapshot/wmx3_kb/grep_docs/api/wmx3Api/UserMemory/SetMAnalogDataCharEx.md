# wmx3Api::UserMemory::SetMAnalogDataCharEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMAnalogDataCharEx
- SetMAnalogDataCharEx
- WMX3APIFUNC SetMAnalogDataCharEx(int addr, char analogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMAnalogDataCharEx ( int addr , char analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetMAnalogDataCharEx ( int addr , char analogData )
```

Source: classwmx3_api_1_1_user_memory.html#a304640ec3e331ac13e34f0160b74243b

Set the value of user memory analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the user memory bytes to.

Remarks

This function sets one byte of the user memory address space to the specified char type analog data value.

This function has a faster response time compared to SetMAnalogDataChar .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
