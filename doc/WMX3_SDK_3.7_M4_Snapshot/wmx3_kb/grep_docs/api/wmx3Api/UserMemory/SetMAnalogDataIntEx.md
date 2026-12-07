# wmx3Api::UserMemory::SetMAnalogDataIntEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMAnalogDataIntEx
- SetMAnalogDataIntEx
- WMX3APIFUNC SetMAnalogDataIntEx(int addr, int analogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMAnalogDataIntEx ( int addr , int analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetMAnalogDataIntEx ( int addr , int analogData )
```

Source: classwmx3_api_1_1_user_memory.html#a70410b679266c12ddfc6d33510c75dea

Set the value of user memory analog data spanning four bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the user memory bytes to.

Remarks

This function sets four bytes of the user memory address space to the specified int type analog data value.

This function has a faster response time compared to SetMAnalogDataInt .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
