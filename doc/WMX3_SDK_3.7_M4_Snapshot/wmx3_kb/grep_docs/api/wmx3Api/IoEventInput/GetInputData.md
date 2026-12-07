# wmx3Api::IOEventInput::GetInputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::IOEventInput
Manual version: 3.6u1

Aliases:
- wmx3Api::IOEventInput::GetInputData
- GetInputData
- wmx3Api::IOEventInput
- WMX3APIFUNC GetInputData(unsigned char* buff, int buffSize, int* dataSize, char *initialState);
- IOEventInput

## Signatures

```cpp
WMX3APIFUNC GetInputData ( unsigned char * buff , int buffSize , int * dataSize , char * initialState ) virtual
```

## Documentation

```cpp
WMX3APIFUNC GetInputData ( unsigned char * buff , int buffSize , int * dataSize , char * initialState ) virtual
```

Source: classwmx3_api_1_1_io_event_input.html#afe5f2a721b4402987022ae6f78d007bc

Convert the values specified in other member variables of the class inheriting this class to a binary representation that can be sent to the engine.

Parameters [out] buff A pointer to a buffer that will contain the binary representation of the member variables. [in] buffSize The size of the buffer in bytes. [out] dataSize A pointer to an int that will contain the size of the binary
representation of the member variables, in bytes. This size of the buffer will be occupied. [out] initialState A pointer to a char that will contain the initialState (triggered or untriggered) of the input function. This determines whether
the event can trigger when the event is enabled.

Implements EventInput .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
