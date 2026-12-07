# wmx3Api::UserMemory::GetMAnalogDataShort

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetMAnalogDataShort
- GetMAnalogDataShort
- WMX3APIFUNC GetMAnalogDataShort(unsigned int addr, short *pAnalogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetMAnalogDataShort ( unsigned int addr , short * pAnalogData )
```

## Documentation

```cpp
WMX3APIFUNC GetMAnalogDataShort ( unsigned int addr , short * pAnalogData )
```

Source: classwmx3_api_1_1_user_memory.html#acf80f6b552e730a848bfa9af1436d685

Get the value of user memory analog data spanning two bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [out] pAnalogData A pointer to a char that will receive the data.

Remarks

This function reads two bytes of the user memory address space and returns the data as a short type analog data value.

If the address of the data read by this function crosses the boundary of a multiple of 64 (addr is 63, 127, 191, 255, etc.), the data is not read atomically. In this case, if the data is overwritten by another thread at the same time,
partially updated data may be read.
