# wmx3Api::LogOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::LogOutput
- LogOutput
- count
- overflowFlag
- cycleCounter

Source pages:
- classwmx3_api_1_1_log_output.html
- classwmx3_api_1_1_log_output.html

Qualified members:
- wmx3Api::LogOutput::count :: unsigned int count
- wmx3Api::LogOutput::overflowFlag :: unsigned char overflowFlag

## Overview

This virtual class defines the interface of the log data to collect. Each module that supports the collection of log data will define a class that inherits this class.

Inheritance diagram for LogOutput:

## Data members

Data member: unsigned int count
Description: The number of cycles of data that have been logged.

Data member: unsigned char overflowFlag
Description: If set to 1, some data that have not yet been retrieved by the GetMemoryLogData function have been discarded, because the buffer memory storing the memory log data ran out of space. If set to 0, there was no overflow error.

Data member: long long cycleCounter [ constants::maxLogOutputDataSize ]
Description: The cycle counter of the cycle that the data is from. The cycle counter increments by 1 each communication cycle. The first "count" indices of this array contains logged data. The data is contained in the elements of the number
of values of the "count" variable from the top of the array.
