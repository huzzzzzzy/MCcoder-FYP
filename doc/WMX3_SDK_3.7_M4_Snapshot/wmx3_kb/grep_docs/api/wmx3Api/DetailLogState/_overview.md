# wmx3Api::DetailLogState

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::DetailLogState
- DetailLogState
- Idle
- WaitingForTrigger
- Running
- Pause
- Stop
- WriteFail
- BufferOverflow
- Finished

Source pages:
- classwmx3_api_1_1_detail_log_state.html
- classwmx3_api_1_1_detail_log_state.html

Enum values:
- wmx3Api::DetailLogState::Idle
- wmx3Api::DetailLogState::WaitingForTrigger
- wmx3Api::DetailLogState::Running
- wmx3Api::DetailLogState::Pause
- wmx3Api::DetailLogState::Stop
- wmx3Api::DetailLogState::WriteFail
- wmx3Api::DetailLogState::BufferOverflow
- wmx3Api::DetailLogState::Finished

## Overview

This enumerator class enumerates the states of data logging channels. There are several more states compared to LogState . Also see Log Statuses .

## Enumerator documentation

Enumerator: wmx3Api::DetailLogState::Idle
Description: Not currently logging data.

Enumerator: wmx3Api::DetailLogState::WaitingForTrigger
Description: Waiting for the trigger condition to start the log operation to be satisfied.

Enumerator: wmx3Api::DetailLogState::Running
Description: Currently logging data.

Enumerator: wmx3Api::DetailLogState::Pause
Description: The log operation is paused.

Enumerator: wmx3Api::DetailLogState::Stop
Description: The log operation is stopped.

Enumerator: wmx3Api::DetailLogState::WriteFail
Description: Logging stopped because of write failure.

Enumerator: wmx3Api::DetailLogState::BufferOverflow
Description: Logging stopped because of buffer overflow.

Enumerator: wmx3Api::DetailLogState::Finished
Description: Finished logging data.
