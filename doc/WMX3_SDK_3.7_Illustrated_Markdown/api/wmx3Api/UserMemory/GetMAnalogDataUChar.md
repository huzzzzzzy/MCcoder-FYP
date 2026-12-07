# wmx3Api::UserMemory::GetMAnalogDataUChar

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::UserMemory

Aliases:
- wmx3Api::UserMemory::GetMAnalogDataUChar
- GetMAnalogDataUChar
- WMX3APIFUNC GetMAnalogDataUChar(unsigned int addr, unsigned char *pAnalogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMAnalogDataUChar ( unsigned int addr , unsigned char * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetMAnalogDataUChar ( unsigned int addr , unsigned char * pAnalogData )
```

Source: classwmx3_api_1_1_user_memory.html#a073fe2716ca882bda292f0d4a30d8320

Get the value of user memory analog data spanning one byte.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads one byte of the user memory address space and returns the data as an unsigned char type analog data value.
