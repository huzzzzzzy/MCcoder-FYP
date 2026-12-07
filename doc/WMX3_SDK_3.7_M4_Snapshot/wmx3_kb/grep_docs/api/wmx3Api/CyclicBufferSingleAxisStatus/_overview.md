# wmx3Api::CyclicBufferSingleAxisStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBufferSingleAxisStatus
- CyclicBufferSingleAxisStatus
- state
- remainCount
- availableCount

Source pages:
- classwmx3_api_1_1_cyclic_buffer_single_axis_status.html
- classwmx3_api_1_1_cyclic_buffer_single_axis_status.html

Qualified members:
- wmx3Api::CyclicBufferSingleAxisStatus::state :: CyclicBufferState::T state
- wmx3Api::CyclicBufferSingleAxisStatus::remainCount :: unsigned int remainCount
- wmx3Api::CyclicBufferSingleAxisStatus::availableCount :: unsigned int availableCount

## Overview

This class contains the current status of the cyclic buffer for a single axis.

## Data members

Data member: CyclicBufferState::T state
Description: The current state of the cyclic buffer.

Data member: unsigned int remainCount
Description: The number of cyclic position commands remaining in the buffer.

Data member: unsigned int availableCount
Description: The number of cyclic position commands that can be added to the buffer.
