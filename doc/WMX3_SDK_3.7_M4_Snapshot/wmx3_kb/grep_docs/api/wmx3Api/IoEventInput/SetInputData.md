# wmx3Api::IOEventInput::SetInputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IOEventInput
Manual version: 3.6u1

Aliases:
- wmx3Api::IOEventInput::SetInputData
- SetInputData
- wmx3Api::IOEventInput
- WMX3APIFUNC SetInputData(int moduleId, unsigned char* data, int dataSize);
- IOEventInput

## Signatures

```cpp
WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , int dataSize ) virtual
```

## Documentation

```cpp
WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , int dataSize ) virtual
```

Source: classwmx3_api_1_1_io_event_input.html#a245a4a84a7b85081693d67aee483dafa

Convert the binary representation of the values specified in other members of the class inheriting this class and copies them back to the other members.

Parameters [in] moduleId The ID of the module that defines the binary representation of the member variables. [in] data A pointer to a buffer that contains the binary representation of the member variables. [in] dataSize The size of the
buffer in bytes.

Implements EventInput .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
