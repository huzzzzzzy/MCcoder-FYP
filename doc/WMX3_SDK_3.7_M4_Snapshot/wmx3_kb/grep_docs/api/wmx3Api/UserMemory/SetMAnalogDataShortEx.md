# wmx3Api::UserMemory::SetMAnalogDataShortEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMAnalogDataShortEx
- SetMAnalogDataShortEx
- WMX3APIFUNC SetMAnalogDataShortEx(int addr, short analogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMAnalogDataShortEx ( int addr , short analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetMAnalogDataShortEx ( int addr , short analogData )
```

Source: classwmx3_api_1_1_user_memory.html#ab348bc2b9d3541ad73fd4f638ab322f8

Set the value of user memory analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the user memory bytes to.

Remarks

This function sets two bytes of the user memory address space to the specified short type analog data value.

This function has a faster response time compared to SetMAnalogDataShort .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
