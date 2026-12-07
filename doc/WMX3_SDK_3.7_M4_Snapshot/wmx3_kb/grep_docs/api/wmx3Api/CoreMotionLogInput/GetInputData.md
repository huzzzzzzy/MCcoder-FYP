# wmx3Api::CoreMotionLogInput::GetInputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CoreMotionLogInput
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionLogInput::GetInputData
- GetInputData
- wmx3Api::CoreMotionLogInput
- WMX3APIFUNC GetInputData(unsigned char* buff, int buffSize, int* dataSize);
- CoreMotionLogInput

## Signatures

```cpp
WMX3APIFUNC GetInputData ( unsigned char * buff , int buffSize , unsigned int * dataSize ) virtual
```

## Documentation

```cpp
WMX3APIFUNC GetInputData ( unsigned char * buff , int buffSize , unsigned int * dataSize ) virtual
```

Source: classwmx3_api_1_1_core_motion_log_input.html#ae050a8f8bdca6792f61e70ed3e49efe4

Convert the values specified in other member variables of the class inheriting this class to a binary representation that can be sent to the engine.

Parameters [out] buff A pointer to a buffer that will contain the binary representation of the member variables. [in] buffSize The size of the buffer in bytes. [out] dataSize A pointer to an unsigned int that will contain the size of the
binary representation of the member variables, in bytes. This size of the buffer will be occupied.

Implements LogInput .
