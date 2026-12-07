# wmx3Api::UserMemory::SetMAnalogDataChar

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::UserMemory

Aliases:
- wmx3Api::UserMemory::SetMAnalogDataChar
- SetMAnalogDataChar
- WMX3APIFUNC SetMAnalogDataChar(int addr, char analogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMAnalogDataChar ( int addr , char analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetMAnalogDataChar ( int addr , char analogData )
```

Source: classwmx3_api_1_1_user_memory.html#a6305ca653e8dc1f1df7ad9183b981a19

Set the value of user memory analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the user memory data. [in] analogData The value of the analog data to set the user memory bytes to.

Remarks

This function sets one byte of the user memory address space to the specified char type analog data value.
