# wmx3Api::ApiBufferStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferStatus
- ApiBufferStatus
- state
- blockCount
- remainingBlockCount
- bufferSize
- freeSize
- execBlockCount
- errorCount
- errorLog
- watchError
- watchErrorCode
- watchErrorAxis

Source pages:
- classwmx3_api_1_1_api_buffer_status.html
- classwmx3_api_1_1_api_buffer_status.html

Qualified members:
- wmx3Api::ApiBufferStatus::state :: ApiBufferState::T state
- wmx3Api::ApiBufferStatus::blockCount :: int blockCount
- wmx3Api::ApiBufferStatus::remainingBlockCount :: int remainingBlockCount
- wmx3Api::ApiBufferStatus::bufferSize :: int bufferSize
- wmx3Api::ApiBufferStatus::freeSize :: int freeSize
- wmx3Api::ApiBufferStatus::execBlockCount :: int execBlockCount
- wmx3Api::ApiBufferStatus::errorCount :: int errorCount
- wmx3Api::ApiBufferStatus::watchError :: bool watchError
- wmx3Api::ApiBufferStatus::watchErrorCode :: int watchErrorCode
- wmx3Api::ApiBufferStatus::watchErrorAxis :: int watchErrorAxis

## Overview

This class contains the current status of an API buffer channnel. Also see API Buffer Statuses .

## Data members

Data member: ApiBufferState::T state
Description: The current state of the API buffer channel.

Data member: int blockCount
Description: The total number of blocks in the API buffer.

Data member: int remainingBlockCount
Description: The number of blocks that remain to be executed in the API buffer.

Data member: int bufferSize
Description: The size of the API buffer in bytes. The buffer size is specified when the API buffer is created using the CreateApiBuffer function.

Data member: int freeSize
Description: The size of the free space in the API buffer in bytes. An API function may fail to be added to the API buffer if there is not enough space remaining in the buffer. Once an API function has been executed from the buffer, the
space it occupied will be freed and this status will increase by the freed amount.

Data member: int execBlockCount
Description: The number of blocks that have been executed from the API buffer.

Data member: int errorCount
Description: The number of errors that have been encountered. The first errorCount indices of the errorLog array will contain the errors that have been returned by API functions called through the API buffer.

Data member: ApiBufferErrorLog errorLog [ constants::maxApiBufferErrorLog ]
Description: An array of ApiBufferErrorLog objects that contain the log of errors that have been returned by API functions called through the API buffer. If the number of encountered errors exceeds maxApiBufferErrorLog , errors will be
deleted in order of oldest to newest.

Data member: bool watchError
Description: This value is TRUE if a watch error has occurred. This value is always FALSE if the watch function is disabled. This value is cleared to FALSE when the SetWatch function updates the watch options.

Data member: int watchErrorCode
Description: This value is set to ServoOffline , AxisAmpAlarm , ServoOff , AxisHardLimit , AxisNearLimit , AxisExternalLimit , or AxisSoftLimit depending on the cause of the watch error. This value has no meaning if the watchError status is
FALSE.

Data member: int watchErrorAxis
Description: This value is set to the axis number of the axis that caused the watch error. This value has no meaning if the watchError status is FALSE.

## SDK 3.7 项目用法

- [buffer](../../../guide/sdk37-compat/buffer.md)
