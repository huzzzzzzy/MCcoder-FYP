# wmx3Api::CoreMotionEventOutput::GetOutputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CoreMotionEventOutput
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventOutput::GetOutputData
- GetOutputData
- wmx3Api::CoreMotionEventOutput
- WMX3APIFUNC GetOutputData(unsigned char* buff, int buffSize, int* dataSize) = 0;
- CoreMotionEventOutput

## Signatures

```cpp
WMX3APIFUNC GetOutputData ( unsigned char * buff , int buffSize , int * dataSize ) virtual
```

## Documentation

```cpp
WMX3APIFUNC GetOutputData ( unsigned char * buff , int buffSize , int * dataSize ) virtual
```

Source: classwmx3_api_1_1_core_motion_event_output.html#a93f6e25e3abfb7047a176f8a6514262e

Convert the values specified in other member variables of the class inheriting this class to a binary representation that can be sent to the engine.

Parameters [out] buff A pointer to a buffer that will contain the binary representation of the member variables. [in] buffSize The size of the buffer in bytes. [out] dataSize A pointer to an unsigned int that will contain the size of the
binary representation of the member variables, in bytes. This size of the buffer will be occupied.

Implements EventOutput .

## SDK 3.7 项目用法

- [event](../../../guide/sdk37-compat/event.md)
