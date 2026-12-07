# wmx3Api::UserMemory::GetMAnalogDataUShortEx

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::UserMemory

Aliases:
- wmx3Api::UserMemory::GetMAnalogDataUShortEx
- GetMAnalogDataUShortEx
- WMX3APIFUNC GetMAnalogDataUShortEx(unsigned int addr, unsigned short *pAnalogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMAnalogDataUShortEx ( unsigned int addr , unsigned short * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetMAnalogDataUShortEx ( unsigned int addr , unsigned short * pAnalogData )
```

Source: classwmx3_api_1_1_user_memory.html#a4cf0eac451462fba8ef6eaa286e550c6

Get the value of user memory analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads two bytes of the user memory address space and returns the data as an unsigned short type analog data value.

This function has a faster response time compared to GetMAnalogDataUShort .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
