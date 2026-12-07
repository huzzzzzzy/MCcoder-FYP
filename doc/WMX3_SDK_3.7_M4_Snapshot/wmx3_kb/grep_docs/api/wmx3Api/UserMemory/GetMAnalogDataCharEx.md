# wmx3Api::UserMemory::GetMAnalogDataCharEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetMAnalogDataCharEx
- GetMAnalogDataCharEx
- WMX3APIFUNC GetMAnalogDataCharEx(unsigned int addr, char *pAnalogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMAnalogDataCharEx ( unsigned int addr , char * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetMAnalogDataCharEx ( unsigned int addr , char * pAnalogData )
```

Source: classwmx3_api_1_1_user_memory.html#ac9d2a508a7e001fb2a7a044081fcf338

Get the value of user memory analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads one byte of the user memory address space and returns the data as a char type analog data value.

This function has a faster response time compared to GetMAnalogDataChar .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
