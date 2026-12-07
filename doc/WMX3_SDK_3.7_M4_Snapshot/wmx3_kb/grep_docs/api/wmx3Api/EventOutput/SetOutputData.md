# wmx3Api::EventOutput::SetOutputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventOutput
Manual version: 3.6u1

Aliases:
- wmx3Api::EventOutput::SetOutputData
- SetOutputData
- wmx3Api::EventOutput
- EventOutput

## Signatures

```cpp
virtual WMX3APIFUNC SetOutputData ( int moduleId , unsigned char * data , int dataSize ) pure virtual
```

## Documentation

```cpp
virtual WMX3APIFUNC SetOutputData ( int moduleId , unsigned char * data , int dataSize ) pure virtual
```

Source: classwmx3_api_1_1_event_output.html#adaea83f2eb42a2c3c64d0b3e261bb45d

Convert the binary representation of the values specified in other members of the class inheriting this class and copies them back to the other members.

Parameters [in] moduleId The ID of the module that defines the binary representation of the member variables. [in] data A pointer to a buffer that contains the binary representation of the member variables. [in] dataSize The size of the
buffer in bytes.

Implemented in CoreMotionEventOutput , ApiBufferEventOutput , IOEventOutput , EventApiEventOutput , and UserMemoryEventOutput .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
