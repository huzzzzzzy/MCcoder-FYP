# wmx3Api::LogInput::SetInputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::LogInput
Manual version: 3.6u1

Aliases:
- wmx3Api::LogInput::SetInputData
- SetInputData
- wmx3Api::LogInput
- LogInput

## Signatures

```cpp
virtual WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , unsigned int dataSize ) pure virtual
```

## Documentation

```cpp
virtual WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , unsigned int dataSize ) pure virtual
```

Source: classwmx3_api_1_1_log_input.html#ad8916faa1877eea3d00125b396e02b74

Convert the binary representation of the values specified in other members of the class inheriting this class and copies them back to the other members.

Parameters [in] moduleId The ID of the module that defines the binary representation of the member variables. [in] data A pointer to a buffer that contains the binary representation of the member variables. [in] dataSize The size of the
buffer in bytes.

Implemented in LogApiLogInput , CoreMotionLogInput , UserMemoryLogInput , EcLogInput , and IOLogInput .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
