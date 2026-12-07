# wmx3Api::LogInput::GetInputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::LogInput
Manual version: 3.6u1

Aliases:
- wmx3Api::LogInput::GetInputData
- GetInputData
- wmx3Api::LogInput
- LogInput

## Signatures

```cpp
virtual WMX3APIFUNC GetInputData ( unsigned char * buff , int buffSize , unsigned int * dataSize ) pure virtual
```

## Documentation

```cpp
virtual WMX3APIFUNC GetInputData ( unsigned char * buff , int buffSize , unsigned int * dataSize ) pure virtual
```

Source: classwmx3_api_1_1_log_input.html#a809571ecd00157b80e5142ad7d6802a7

Convert the values specified in other member variables of the class inheriting this class to a binary representation that can be sent to the engine.

Parameters [out] buff A pointer to a buffer that will contain the binary representation of the member variables. [in] buffSize The size of the buffer in bytes. [out] dataSize A pointer to an unsigned int that will contain the size of the
binary representation of the member variables, in bytes. This size of the buffer will be occupied.

Implemented in LogApiLogInput , CoreMotionLogInput , UserMemoryLogInput , EcLogInput , and IOLogInput .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
