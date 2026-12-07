# wmx3Api::UserMemory::SetMAnalogDataUCharEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMAnalogDataUCharEx
- SetMAnalogDataUCharEx
- WMX3APIFUNC SetMAnalogDataUCharEx(int addr, unsigned char analogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMAnalogDataUCharEx ( int addr , unsigned char analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetMAnalogDataUCharEx ( int addr , unsigned char analogData )
```

Source: classwmx3_api_1_1_user_memory.html#a71da94dff0549dbfc8088d9c98a00614

Set the value of user memory analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the user memory bytes to.

Remarks

This function sets one byte of the user memory address space to the specified unsigned char type analog data value.

This function has a faster response time compared to SetMAnalogDataUChar .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
