# wmx3Api::Log::SetCustomLog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Log
Manual version: 3.6u1

Aliases:
- wmx3Api::Log::SetCustomLog
- SetCustomLog
- wmx3Api::Log
- Log

## Signatures

```cpp
WMX3APIFUNC SetCustomLog ( unsigned int channel , unsigned int moduleId , void * data , unsigned int dataSize , LogType::T type )
```

## Documentation

```cpp
WMX3APIFUNC SetCustomLog ( unsigned int channel , unsigned int moduleId , void * data , unsigned int dataSize , LogType::T type )
```

Source: classwmx3_api_1_1_log.html#a3b2c05c31ade29dfa4e3ee3d3dc9cbf1

Reserved.

Parameters [in] channel The channel of the log operation. Each channel operates independently from all other channels. The first channel is 0. The number of available channels is defined by the maxLogChannel constant. [in] moduleId The
module ID of the module that defines the class inheriting LogInput passed to data. [in] data A pointer to an object of a class that inherits the LogInput class. [in] dataSize The size of the object passed to data, in bytes. [in] type The
type of log to set.
