# wmx3Api::CyclicBufferState

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBufferState
- CyclicBufferState
- Stopped
- ExecutingCommand
- WaitingForCommand
- MaxAccError

Source pages:
- classwmx3_api_1_1_cyclic_buffer_state.html
- classwmx3_api_1_1_cyclic_buffer_state.html

Enum values:
- wmx3Api::CyclicBufferState::Stopped
- wmx3Api::CyclicBufferState::ExecutingCommand
- wmx3Api::CyclicBufferState::WaitingForCommand
- wmx3Api::CyclicBufferState::MaxAccError

## Overview

This enumerator class enumerates the states of cyclic buffer channels.

## Enumerator documentation

Enumerator: wmx3Api::CyclicBufferState::Stopped
Description: The axis is not executing a cyclic position command buffer.

Enumerator: wmx3Api::CyclicBufferState::ExecutingCommand
Description: The axis is executing a cyclic position command buffer.

Enumerator: wmx3Api::CyclicBufferState::WaitingForCommand
Description: The axis has paused execution of the cyclic position command buffer because the buffer is empty. Execution will automatically resume when additional position command data is appended to the buffer.

Enumerator: wmx3Api::CyclicBufferState::MaxAccError
Description: The axis is decelerating to a stop because the maximum acceleration tolerance was exceeded.
