# wmx3Api::ApiBufferEventOutput::SetOutputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ApiBufferEventOutput
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferEventOutput::SetOutputData
- SetOutputData
- wmx3Api::ApiBufferEventOutput
- WMX3APIFUNC SetOutputData(int moduleId, unsigned char* data, int dataSize);
- ApiBufferEventOutput

## Signatures

```cpp
WMX3APIFUNC SetOutputData ( int moduleId , unsigned char * data , int dataSize ) virtual
```

## Documentation

```cpp
WMX3APIFUNC SetOutputData ( int moduleId , unsigned char * data , int dataSize ) virtual
```

Source: classwmx3_api_1_1_api_buffer_event_output.html#a5f26d90e84d8f4885c86247e2153c4c4

Convert the binary representation of the values specified in other members of the class inheriting this class and copies them back to the other members.

Parameters [in] moduleId The ID of the module that defines the binary representation of the member variables. [in] data A pointer to a buffer that contains the binary representation of the member variables. [in] dataSize The size of the
buffer in bytes.

Implements EventOutput .
