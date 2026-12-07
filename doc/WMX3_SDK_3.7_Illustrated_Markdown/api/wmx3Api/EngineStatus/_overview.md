# wmx3Api::EngineStatus

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api

Aliases:
- wmx3Api::EngineStatus
- EngineStatus
- state
- error
- numOfInterrupts
- interrupts

Source pages:
- classwmx3_api_1_1_engine_status.html
- classwmx3_api_1_1_engine_status.html

Qualified members:
- wmx3Api::EngineStatus::state :: EngineState::T state
- wmx3Api::EngineStatus::error :: unsigned int error
- wmx3Api::EngineStatus::numOfInterrupts :: int numOfInterrupts

## Overview

This class contains the current status of the engine.

## Data members

Data member: EngineState::T state
Description: The current state of the engine.

Data member: unsigned int error
Description: The error state of the engine.

Data member: int numOfInterrupts
Description: The number of cyclic interrupts that are running.

Data member: InterruptData interrupts [ constants::maxInterrupts ]
Description: The data for each interrupt.
