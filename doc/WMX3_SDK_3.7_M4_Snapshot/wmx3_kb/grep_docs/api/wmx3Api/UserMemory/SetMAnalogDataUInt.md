# wmx3Api::UserMemory::SetMAnalogDataUInt

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMAnalogDataUInt
- SetMAnalogDataUInt
- WMX3APIFUNC SetMAnalogDataUInt(int addr, unsigned int analogData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMAnalogDataUInt ( int addr , unsigned int analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetMAnalogDataUInt ( int addr , unsigned int analogData )
```

Source: classwmx3_api_1_1_user_memory.html#a6636978dd26e4d6b12b9c72ff0bde489

Set the value of user memory analog data spanning four bytes.

Parameters [in] addr The byte address of the first byte of the user memory data. [in] analogData The value of the analog data to set the user memory bytes to.

Remarks

This function sets four bytes of the user memory address space to the specified unsigned int type analog data value. of the user memory.

If the address of the data set by this function crosses the boundary of a multiple of 64 (addr is 61-63, 125-127, 189-191, 253-255, etc.), the data is not set atomically. In this case, if the data is read by another thread at the same time,
partially updated data may be read.
