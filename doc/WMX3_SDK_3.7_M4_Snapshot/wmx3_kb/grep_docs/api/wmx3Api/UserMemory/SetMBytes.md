# wmx3Api::UserMemory::SetMBytes

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::SetMBytes
- SetMBytes
- WMX3APIFUNC SetMBytes(unsigned int addr, unsigned int size, unsigned char *pData);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC SetMBytes ( unsigned int addr , unsigned int size , unsigned char * pData )
```

## Documentation

```cpp
WMX3APIFUNC SetMBytes ( unsigned int addr , unsigned int size , unsigned char * pData )
```

Source: classwmx3_api_1_1_user_memory.html#af04acf54df9f474302275e3ad2842116

Set the value of multiple user memory bytes.

Parameters [in] addr The byte address of the head byte. [in] size The number of bytes to set. [in] pData A pointer to an unsigned char array that contains the values to set the bytes to. The size of the array must be greater than or equal
to the size parameter.

Remarks

The maximum number of bytes that this function can write per function call is maxUserMemoryReadWriteBytes . If this size is exceeded, an error will be returned. To write a greater range of the user memory space, call this function multiple
times.

This function does not set the specified data atomically. If the data is read by another thread at the same time, partially updated data may be read.
