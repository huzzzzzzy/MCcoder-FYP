# wmx3Api::UserMemory::GetMAnalogDataInt

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetMAnalogDataInt
- GetMAnalogDataInt
- WMX3APIFUNC GetMAnalogDataInt(unsigned int addr, int *pAnalogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMAnalogDataInt ( unsigned int addr , int * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetMAnalogDataInt ( unsigned int addr , int * pAnalogData )
```

Source: classwmx3_api_1_1_user_memory.html#a6c8b693bae31d30a9687b998cb2da7de

Get the value of user memory analog data spanning four bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads four bytes of the user memory address space and returns the data as an int type analog data value.

If the address of the data read by this function crosses the boundary of a multiple of 64 (addr is 61-63, 125-127, 189-191, 253-255, etc.), the data is not read atomically. In this case, if the data is overwritten by another thread at the
same time, partially updated data may be read.
