# wmx3Api::MemoryLogDatas

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::MemoryLogDatas
- MemoryLogDatas
- cycleCounter
- logAxisData
- logIOData
- logMData

Source pages:
- classwmx3_api_1_1_memory_log_datas.html
- classwmx3_api_1_1_memory_log_datas.html

Qualified members:
- wmx3Api::MemoryLogDatas::cycleCounter :: long long cycleCounter
- wmx3Api::MemoryLogDatas::logIOData :: MemoryLogIOData logIOData
- wmx3Api::MemoryLogDatas::logMData :: MemoryLogMData logMData

## Overview

This class contains data that has been logged using the memory log operation. This class contains data for one cycle.

## Data members

Data member: long long cycleCounter
Description: The cycle counter of the cycle that the data is from. The cycle counter increments by 1 each communication cycle.

Data member: MemoryLogAxisData logAxisData [ constants::maxMemLogAxesSize ]
Description: The logged axis data for this cycle. The axes to collect log data for is specified by the SetMemoryLog function.

Data member: MemoryLogIOData logIOData
Description: The logged I/O data for this cycle. The regions of I/O that are recorded are specified by the SetMemoryIOLog function.

Data member: MemoryLogMData logMData
Description: The logged user memory data for this cycle. The regions of user memory that are recorded are specified by the SetMemoryMLog function.
