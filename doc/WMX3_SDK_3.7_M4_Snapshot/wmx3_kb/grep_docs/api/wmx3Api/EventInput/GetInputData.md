# wmx3Api::EventInput::GetInputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventInput
Manual version: 3.6u1

Aliases:
- wmx3Api::EventInput::GetInputData
- GetInputData
- wmx3Api::EventInput
- EventInput

## Signatures

```cpp
virtual WMX3APIFUNC GetInputData ( unsigned char * buff , int buffSize , int * dataSize , char * initialState ) pure virtual
```

## Documentation

```cpp
virtual WMX3APIFUNC GetInputData ( unsigned char * buff , int buffSize , int * dataSize , char * initialState ) pure virtual
```

Source: classwmx3_api_1_1_event_input.html#ad2a0b4e2f52c779f4456ebfdbe08b813

Convert the values specified in other member variables of the class inheriting this class to a binary representation that can be sent to the engine.

Parameters [out] buff A pointer to a buffer that will contain the binary representation of the member variables. [in] buffSize The size of the buffer in bytes. [out] dataSize A pointer to an int that will contain the size of the binary
representation of the member variables, in bytes. This size of the buffer will be occupied. [out] initialState A pointer to a char that will contain the initialState (triggered or untriggered) of the input function. This determines whether
the event can trigger when the event is enabled.

Implemented in CoreMotionEventInput , IOEventInput , EventApiEventInput , and UserMemoryEventInput .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
