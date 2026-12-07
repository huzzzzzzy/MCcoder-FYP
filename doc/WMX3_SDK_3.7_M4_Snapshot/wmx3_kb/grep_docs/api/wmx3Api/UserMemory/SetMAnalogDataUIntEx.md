# wmx3Api::UserMemory::SetMAnalogDataUIntEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMAnalogDataUIntEx
- SetMAnalogDataUIntEx
- WMX3APIFUNC SetMAnalogDataUIntEx(int addr, unsigned int analogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMAnalogDataUIntEx ( int addr , unsigned int analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetMAnalogDataUIntEx ( int addr , unsigned int analogData )
```

Source: classwmx3_api_1_1_user_memory.html#a67fda7b04a3a082561b68fe65fd74a15

Set the value of user memory analog data spanning four bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the user memory bytes to.

Remarks

This function sets four bytes of the user memory address space to the specified unsigned int type analog data value.

This function has a faster response time compared to SetMAnalogDataUInt .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
