# wmx3Api::UserMemory::GetMAnalogDataIntEx

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetMAnalogDataIntEx
- GetMAnalogDataIntEx
- WMX3APIFUNC GetMAnalogDataIntEx(unsigned int addr, int *pAnalogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMAnalogDataIntEx ( unsigned int addr , int * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetMAnalogDataIntEx ( unsigned int addr , int * pAnalogData )
```

Source: classwmx3_api_1_1_user_memory.html#a8ab1bef01839656e433d653d8b562083

Get the value of user memory analog data spanning four bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads four bytes of the user memory address space and returns the data as an int type analog data value.

This function has a faster response time compared to GetMAnalogDataInt .

Because of the difference in the data flow channel, this function cannot be called from an ApiBuffer .
