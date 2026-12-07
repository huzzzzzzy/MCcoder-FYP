# wmx3Api::EventInput::SetInputData

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::EventInput

Aliases:
- wmx3Api::EventInput::SetInputData
- SetInputData
- wmx3Api::EventInput
- EventInput

## Signatures

```cpp
virtual WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , int dataSize ) pure virtual
```

## Documentation

```cpp
virtual WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , int dataSize ) pure virtual
```

Source: classwmx3_api_1_1_event_input.html#a2d88043a301fd052ef48fd1c6cd4613e

Convert the binary representation of the values specified in other members of the class inheriting this class and copies them back to the other members.

Parameters [in] moduleId The ID of the module that defines the binary representation of the member variables. [in] data A pointer to a buffer that contains the binary representation of the member variables. [in] dataSize The size of the
buffer in bytes.

Implemented in CoreMotionEventInput , IOEventInput , EventApiEventInput , and UserMemoryEventInput .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
