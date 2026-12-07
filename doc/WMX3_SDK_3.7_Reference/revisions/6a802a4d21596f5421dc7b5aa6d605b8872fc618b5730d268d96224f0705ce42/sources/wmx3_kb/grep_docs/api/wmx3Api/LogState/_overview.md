# wmx3Api::LogState

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api

Aliases:
- wmx3Api::LogState
- LogState
- Idle
- Running
- WriteFail
- BufferOverflow
- Finished

Source pages:
- classwmx3_api_1_1_log_state.html
- classwmx3_api_1_1_log_state.html

Enum values:
- wmx3Api::LogState::Idle
- wmx3Api::LogState::Running
- wmx3Api::LogState::WriteFail
- wmx3Api::LogState::BufferOverflow
- wmx3Api::LogState::Finished

## Overview

This enumerator class enumerates the states of data logging channels. Also see Log Statuses .

## Enumerator documentation

Enumerator: wmx3Api::LogState::Idle
Description: Not currently logging data.

Enumerator: wmx3Api::LogState::Running
Description: Currently logging data.

Enumerator: wmx3Api::LogState::WriteFail
Description: Logging stopped because of write failure.

Enumerator: wmx3Api::LogState::BufferOverflow
Description: Logging stopped because of buffer overflow.

Enumerator: wmx3Api::LogState::Finished
Description: Finished logging data.
