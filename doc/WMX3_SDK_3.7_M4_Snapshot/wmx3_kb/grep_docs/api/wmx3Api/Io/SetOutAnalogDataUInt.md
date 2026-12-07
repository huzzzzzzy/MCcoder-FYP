# wmx3Api::IO::SetOutAnalogDataUInt

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IO
Manual version: 3.6u1

Aliases:
- wmx3Api::IO::SetOutAnalogDataUInt
- SetOutAnalogDataUInt
- WMX3APIFUNC SetOutAnalogDataUInt(int addr, unsigned int analogData);
- wmx3Api::IO
- IO

## Signatures

```cpp
WMX3APIFUNC SetOutAnalogDataUInt ( int addr , unsigned int analogData )
```

## Documentation

```cpp
WMX3APIFUNC SetOutAnalogDataUInt ( int addr , unsigned int analogData )
```

Source: classwmx3_api_1_1_io.html#a600f93c50905c7209f67763ebd61ee0e

Set the value of output analog data spanning four bytes.

Parameters [in] addr The byte address of the first byte of the analog data. [in] analogData The value of the analog data to set the output bytes to.

Remarks

This function sets four bytes of the output address space to the specified unsigned int type analog data value.

If the address of the data set by this function crosses the boundary of a multiple of 64 (addr is 61-63, 125-127, 189-191, 253-255, etc.), the data is not set atomically. In this case, if the data is read by another thread at the same time,
partially updated data may be read.

It is recommended to use SetOutAnalogDataUIntEx for faster response.

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
