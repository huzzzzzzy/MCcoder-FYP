# wmx3Api::IOLogInput::SetInputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IOLogInput
Manual version: 3.6u1

Aliases:
- wmx3Api::IOLogInput::SetInputData
- SetInputData
- wmx3Api::IOLogInput
- WMX3APIFUNC SetInputData(int moduleId, unsigned char* data, int dataSize);
- IOLogInput

## Signatures

```cpp
WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , unsigned int dataSize ) virtual
```

## Documentation

```cpp
WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , unsigned int dataSize ) virtual
```

Source: classwmx3_api_1_1_io_log_input.html#aa1bab941158b4c8888637dac84a7dcee

Convert the binary representation of the values specified in other members of the class inheriting this class and copies them back to the other members.

Parameters [in] moduleId The ID of the module that defines the binary representation of the member variables. [in] data A pointer to a buffer that contains the binary representation of the member variables. [in] dataSize The size of the
buffer in bytes.

Implements LogInput .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
