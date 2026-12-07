# wmx3Api::EventOutput::GetOutputData

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


Kind: method family
Owner: wmx3Api::EventOutput

Aliases:
- wmx3Api::EventOutput::GetOutputData
- GetOutputData
- wmx3Api::EventOutput
- EventOutput

## Signatures

```cpp
virtual WMX3APIFUNC GetOutputData ( unsigned char * buff , int buffSize , int * dataSize ) pure virtual
```

## Documentation

```cpp
virtual WMX3APIFUNC GetOutputData ( unsigned char * buff , int buffSize , int * dataSize ) pure virtual
```

Source: classwmx3_api_1_1_event_output.html#a1632bef6c1a19f3674a635e8763c7136

Convert the values specified in other member variables of the class inheriting this class to a binary representation that can be sent to the engine.

Parameters [out] buff A pointer to a buffer that will contain the binary representation of the member variables. [in] buffSize The size of the buffer in bytes. [out] dataSize A pointer to an unsigned int that will contain the size of the
binary representation of the member variables, in bytes. This size of the buffer will be occupied.

Implemented in CoreMotionEventOutput , ApiBufferEventOutput , IOEventOutput , EventApiEventOutput , and UserMemoryEventOutput .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
