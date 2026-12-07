# wmx3Api::UserMemory::GetUserMemoryAddress

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::UserMemory
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemory::GetUserMemoryAddress
- GetUserMemoryAddress
- void GetUserMemoryAddress(void **pptr);
- wmx3Api::UserMemory
- UserMemory

## Signatures

```cpp
WMX3APIFUNC GetUserMemoryAddress ( void ** pptr )
```

## Documentation

```cpp
WMX3APIFUNC GetUserMemoryAddress ( void ** pptr )
```

Source: classwmx3_api_1_1_user_memory.html#a53d02a2a5b9103ca289f1b1886abd70c

Get a pointer to the memory address of the user memory address space.

Parameters [out] pptr A pointer to a pointer that will be return the memory address of the user memory address space.

Remarks

This function returns a pointer to the user memory address space. This allows direct access of the user memory.

This function will return an error if a valid pointer to the user memory address space cannot be obtained.

The pointer to the user memory address space will become invalid after the UserMemory object that calls this function is destroyed. Using the pointer after this function is destroyed could cause a system error.

This function is not supported in the .NET CLR library.
