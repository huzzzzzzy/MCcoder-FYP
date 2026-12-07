# wmx3Api::EventApiEventInput::SetInputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::EventApiEventInput
Manual version: 3.6u1

Aliases:
- wmx3Api::EventApiEventInput::SetInputData
- SetInputData
- wmx3Api::EventApiEventInput
- WMX3APIFUNC SetInputData(int moduleId, unsigned char* data, int dataSize);
- EventApiEventInput

## Signatures

```cpp
WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , int dataSize ) virtual
```

## Documentation

```cpp
WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , int dataSize ) virtual
```

Source: classwmx3_api_1_1_event_api_event_input.html#a245a4a84a7b85081693d67aee483dafa

Convert the binary representation of the values specified in other members of the class inheriting this class and copies them back to the other members.

Parameters [in] moduleId The ID of the module that defines the binary representation of the member variables. [in] data A pointer to a buffer that contains the binary representation of the member variables. [in] dataSize The size of the
buffer in bytes.

Implements EventInput .
