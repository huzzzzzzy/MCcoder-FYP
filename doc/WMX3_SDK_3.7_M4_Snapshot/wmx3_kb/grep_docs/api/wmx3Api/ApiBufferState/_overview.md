# wmx3Api::ApiBufferState

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferState
- ApiBufferState
- Idle
- Active
- Stop
- Delay

Source pages:
- classwmx3_api_1_1_api_buffer_state.html
- classwmx3_api_1_1_api_buffer_state.html

Enum values:
- wmx3Api::ApiBufferState::Idle
- wmx3Api::ApiBufferState::Active
- wmx3Api::ApiBufferState::Stop
- wmx3Api::ApiBufferState::Delay

## Overview

This enumerator class enumerates the states of an API buffer channel.

## Enumerator documentation

Enumerator: wmx3Api::ApiBufferState::Idle
Description: The API buffer channel has not been created yet.

Enumerator: wmx3Api::ApiBufferState::Active
Description: The API buffer channel is active and is executing a sequence of APIs. The API buffer will remain in this state after the last API function in the API buffer has been executed. When another API function is added to the buffer,
execution will automatically resume.

Enumerator: wmx3Api::ApiBufferState::Stop
Description: The API buffer channel is inactive and not executing APIs.

Enumerator: wmx3Api::ApiBufferState::Delay
Description: Execution of the API buffer is temporarily stopped because of the functions ApiBuffer::Wait and ApiBuffer::Sleep . The API buffer will not change to this state while executing Motion::Wait .
