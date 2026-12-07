# wmx3Api::MemoryLogData

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api

Aliases:
- wmx3Api::MemoryLogData
- MemoryLogData
- count
- overflowFlag
- logData

Source pages:
- classwmx3_api_1_1_memory_log_data.html
- classwmx3_api_1_1_memory_log_data.html

Qualified members:
- wmx3Api::MemoryLogData::count :: unsigned int count
- wmx3Api::MemoryLogData::overflowFlag :: unsigned char overflowFlag

## Overview

This class contains data that has been logged using the memory log operation. This class contains data over multiple cycles.

## Data members

Data member: unsigned int count
Description: The number of cycles of data that have been logged.

Data member: unsigned char overflowFlag
Description: If set to 1, some data that have not yet been retrieved by the GetMemoryLogData function have been discarded, because the buffer memory storing the memory log data ran out of space. If set to 0, there was no overflow error.

Data member: MemoryLogDatas logData [ constants::maxMemLogDataSize ]
Description: The log data over the number of cycles in the "count" variable. The first "count" indices of this array contains logged data.
