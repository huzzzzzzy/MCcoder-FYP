# wmx3Api::LogOutput::SetOutputData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::LogOutput
Manual version: 3.6u1

Aliases:
- wmx3Api::LogOutput::SetOutputData
- SetOutputData
- wmx3Api::LogOutput

## Signatures

```cpp
virtual WMX3APIFUNC SetOutputData ( int moduleId , unsigned char * cfgData , unsigned int cfgDataSize , unsigned char * data , unsigned int dataSize , unsigned int dataIndex , unsigned int storeIndex ) pure virtual
```

## Documentation

```cpp
virtual WMX3APIFUNC SetOutputData ( int moduleId , unsigned char * cfgData , unsigned int cfgDataSize , unsigned char * data , unsigned int dataSize , unsigned int dataIndex , unsigned int storeIndex ) pure virtual
```

Source: classwmx3_api_1_1_log_output.html#a48c6af0322e0af296380159533b3fb23

Reads the two binary representations of the input as the settings of the log data to be retrieved and the values of the member variables contained in the derived class of this class. Assign the value of the read member variable to each
member variable of the derived class that called this function, according to the setting that was read.

Parameters [in] moduleId ID number of the module that defines how to read the binary representation. [in] cfgData A pointer to the buffer that the settings of the log data to be retrieved are contained as a binary representation. [in]
cfgDataSize The size of the buffer that the settings of the log data to be retrieved are contained as a binary representation. The units are bytes. [in] data A pointer to the buffer that the values of the member variables are contained as a
binary representation. [in] dataSize The size of the buffer that the values of the member variables are contained as a binary representation. The units are bytes. [in] dataIndex The index of the buffer that the values of the member
variables are contained as a binary representation. [in] storeIndex The index to store the value of the member variable that read.

Implemented in LogApiLogOutput , CoreMotionLogOutput , UserMemoryLogOutput , EcLogOutput , and IoLogOutput .
