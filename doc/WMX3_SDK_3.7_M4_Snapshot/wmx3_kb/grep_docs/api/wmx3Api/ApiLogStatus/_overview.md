# wmx3Api::ApiLogStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiLogStatus
- ApiLogStatus
- state
- queueSize
- dataSize
- errorCode

Source pages:
- classwmx3_api_1_1_api_log_status.html
- classwmx3_api_1_1_api_log_status.html

Qualified members:
- wmx3Api::ApiLogStatus::state :: ApiLogState::T state
- wmx3Api::ApiLogStatus::queueSize :: unsigned int queueSize
- wmx3Api::ApiLogStatus::dataSize :: unsigned int dataSize
- wmx3Api::ApiLogStatus::errorCode :: int errorCode

## Overview

This class contains the status of the API log.

## Data members

Data member: ApiLogState::T state
Description: The current state of the API log.

Data member: unsigned int queueSize
Description: The size of the memory buffer of the API log.

Data member: unsigned int dataSize
Description: The size of the data in the memory buffer of the API log.

Data member: int errorCode
Description: The error code of the last error encountered by the API log. The error codes are defined in ErrorCode .
