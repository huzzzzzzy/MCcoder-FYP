# wmx3Api::UserMemory::GetMAnalogDataUIntEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetMAnalogDataUIntEx
- GetMAnalogDataUIntEx
- WMX3APIFUNC GetMAnalogDataUIntEx(unsigned int addr, unsigned int *pAnalogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMAnalogDataUIntEx ( unsigned int addr , unsigned int * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetMAnalogDataUIntEx ( unsigned int addr , unsigned int * pAnalogData )
```

Source: classwmx3_api_1_1_user_memory.html#a8f8adcfa9df19978481b2b7f881dd81a

Get the value of user memory analog data spanning four bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads four bytes of the user memory address space and returns the data as an unsigned int type analog data value.

This function has a faster response time compared to GetMAnalogDataUInt .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
