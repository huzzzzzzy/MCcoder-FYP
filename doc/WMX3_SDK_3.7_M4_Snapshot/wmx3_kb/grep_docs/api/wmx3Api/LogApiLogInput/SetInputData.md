# wmx3Api::LogApiLogInput::SetInputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::LogApiLogInput
Manual version: 3.6u1

Aliases:
- wmx3Api::LogApiLogInput::SetInputData
- SetInputData
- wmx3Api::LogApiLogInput
- WMX3APIFUNC SetInputData(int moduleId, unsigned char* data, int dataSize);
- LogApiLogInput

## Signatures

```cpp
WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , unsigned int dataSize ) virtual
```

## Documentation

```cpp
WMX3APIFUNC SetInputData ( int moduleId , unsigned char * data , unsigned int dataSize ) virtual
```

Source: classwmx3_api_1_1_log_api_log_input.html#aa1bab941158b4c8888637dac84a7dcee

Convert the binary representation of the values specified in other members of the class inheriting this class and copies them back to the other members.

Parameters [in] moduleId The ID of the module that defines the binary representation of the member variables. [in] data A pointer to a buffer that contains the binary representation of the member variables. [in] dataSize The size of the
buffer in bytes.

Implements LogInput .
