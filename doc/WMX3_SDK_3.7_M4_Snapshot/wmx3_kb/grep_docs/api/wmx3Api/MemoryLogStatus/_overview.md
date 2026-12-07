# wmx3Api::MemoryLogStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::MemoryLogStatus
- MemoryLogStatus
- bufferOpened
- logState
- samplesToCollect
- samplesCollected
- usageRate
- overflowFlag
- interruptPeriod

Source pages:
- classwmx3_api_1_1_memory_log_status.html
- classwmx3_api_1_1_memory_log_status.html

Qualified members:
- wmx3Api::MemoryLogStatus::bufferOpened :: bool bufferOpened
- wmx3Api::MemoryLogStatus::logState :: LogState::T logState
- wmx3Api::MemoryLogStatus::samplesToCollect :: unsigned int samplesToCollect
- wmx3Api::MemoryLogStatus::samplesCollected :: unsigned int samplesCollected
- wmx3Api::MemoryLogStatus::usageRate :: double usageRate
- wmx3Api::MemoryLogStatus::overflowFlag :: unsigned char overflowFlag
- wmx3Api::MemoryLogStatus::interruptPeriod :: double interruptPeriod

## Overview

This class contains the status of a memory log operation.

## Data members

Data member: bool bufferOpened
Description: If TRUE, the memory log buffer for this channel is opened. If FALSE, the memory log buffer for this channel is not opened.

Data member: LogState::T logState
Description: The state of the memory logging operation.

Data member: unsigned int samplesToCollect
Description: The total number of samples to be collected during the logging operation. [samples].

Data member: unsigned int samplesCollected
Description: The number of samples that have been collected in the logging operation. [samples].

Data member: double usageRate
Description: Contains the ratio of the amount of memory log buffer space occupied to the total amount of memory log buffer space. This value is between 0 and 1.

Data member: unsigned char overflowFlag
Description: If this value is 1, overflow has occurred. If the amount of memory log buffer space occupied exceeds the total amount of memory log buffer space, overflow will occur and some log data will be lost. To prevent overflow, free the
memory log buffer space by periodically reading data from it. If this value is 0, overflow has not occurred.

Data member: double interruptPeriod
Description: The period of the interrupt (cyclic handler) that processes this memory log channel. [ms].
