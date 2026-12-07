# wmx3Api::LogErrorCode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::LogErrorCode
- LogErrorCode
- LogTimeIsZero
- LogBufferIsNotOpened
- LogBufferAlreadyOpened
- LogBufferAlreadyClosed
- LogBufferOpenFailed
- LogBufferIsNull
- LockLogBufferFailed
- SetLogIsNotFinished
- LogBufferDataNotFound
- CurrentlyCollectingLogData
- CurrentlyNotCollectingLogData
- LengthOutOfRange
- FilePathStringTooLarge
- FileNameNotSpecified
- FileDirectoryNotSpecified
- PrecisionOutOfRange
- InvalidFilePath
- TriggerEventCountOutOfRange
- TriggerEventIDOutOfRange
- SamplingPeriodOutOfRange
- MaxLogFileCountSetButNotMaxLogFileSize
- IOFormatCountOutOfRange
- UserMemoryFormatCountOutOfRange
- DataSourceModuleNotLoaded
- NoMoreLogData

Source pages:
- classwmx3_api_1_1_log_error_code.html
- classwmx3_api_1_1_log_error_code.html
- classwmx3_api_1_1_log_error_code.html

Enum values:
- wmx3Api::LogErrorCode::LogTimeIsZero
- wmx3Api::LogErrorCode::LogBufferIsNotOpened
- wmx3Api::LogErrorCode::LogBufferAlreadyOpened
- wmx3Api::LogErrorCode::LogBufferAlreadyClosed
- wmx3Api::LogErrorCode::LogBufferOpenFailed
- wmx3Api::LogErrorCode::LogBufferIsNull
- wmx3Api::LogErrorCode::LockLogBufferFailed
- wmx3Api::LogErrorCode::SetLogIsNotFinished
- wmx3Api::LogErrorCode::LogBufferDataNotFound
- wmx3Api::LogErrorCode::CurrentlyCollectingLogData
- wmx3Api::LogErrorCode::CurrentlyNotCollectingLogData
- wmx3Api::LogErrorCode::LengthOutOfRange
- wmx3Api::LogErrorCode::FilePathStringTooLarge
- wmx3Api::LogErrorCode::FileNameNotSpecified
- wmx3Api::LogErrorCode::FileDirectoryNotSpecified
- wmx3Api::LogErrorCode::PrecisionOutOfRange
- wmx3Api::LogErrorCode::InvalidFilePath
- wmx3Api::LogErrorCode::TriggerEventCountOutOfRange
- wmx3Api::LogErrorCode::TriggerEventIDOutOfRange
- wmx3Api::LogErrorCode::SamplingPeriodOutOfRange
- wmx3Api::LogErrorCode::MaxLogFileCountSetButNotMaxLogFileSize
- wmx3Api::LogErrorCode::IOFormatCountOutOfRange
- wmx3Api::LogErrorCode::UserMemoryFormatCountOutOfRange
- wmx3Api::LogErrorCode::DataSourceModuleNotLoaded
- wmx3Api::LogErrorCode::NoMoreLogData

## Overview

This enumerator class enumerates the WMX3 log library error codes.

Inheritance diagram for LogErrorCode:

## Data members

Data member: enum { None = 0x0, StartProcessFailed = 0x00000100, StartProcessNull , StartProcessMaxInstance , StartProcessLockError , StartProcessWaitEventFailed , StartProcessWaitTimeout , MemoryAllocFailed , IMLibIsNotRunning ,
ControlChannelLockFailed , ControlChannelEventFailed , ControlChannelWaitEventFailed , ControlChannelSharedMemoryFailed , ControlChannelLockWaitTimeOut , APIChannelError , APIChannelTimeOut , StatusChannelError , RtssFileNotFoundError ,
RtssStartError , RequestChannelTimeOut , FreeChannelTimeOut , CloseDeviceTimeOut , RequestChannelFailed , ReachMaxChannelNumber , FreeChannelFailed , InvalidChannelId , CloseDeviceFailed , StatusChannelNull , StatusChannelIdError ,
StatusSharedMemoryChannelIndexError , StatusChannelGettingInitialData , RequestQueueFailed , InvalidQueueId , InvalidQueueSize , RequestQueueTimeout , InvalidQueue , FreeQueueTimeout , InvalidQueueControlCommand , ControlQueueTimeout ,
SetQueueOptionsTimeout , FreeQueueFailed , RequestQueueIDAlreadyUsed , CreateDeviceLockError , CloseDeviceLockError , SetDeviceNameTimeout , GetActiveDeviceTimeout , DeviceIsNull , InvalidModuleId , InvalidDeterMode , NoSupportedFunction ,
CommandInvalidQueueId , CommandQueueAddFailed , CommandQueueIsFull , CommandQueueAddTimeOut , IMVersionMismatch , ModuleVersionMismatch , CommandIdLockError , CommandIdGetError , CallbackMallocFailed , CallbackThreadNull ,
CallbackThreadError , CallbackThreadTimeOut , IMLibNullParam , IMLibInvalidParam , ConflictingErrorCode , UtilDataChnlSizeTooSmall , UtilBuffAndDataSizeDiff , UtilNoEnoughDataChnlSize , UtilReachMaxDataChnlSize , UtilIndexOutOfRange ,
UtilInitFailed , UtilLockFailed , UtilQueueFull , UtilQueueEmpty , UtilBufferSizeNotEnough , WaitForDeviceEventTimeout , DeviceEventProcessFailed , ImCommandNotMatched , ApiLogCreateQueueFailed , ApiLogIsNotSet , ApiLogIsRunning ,
ApiLogIsNotRunning , ApiLogQueueError , ApiLogOpenFileFailed , ApiLogWriteFileFailed , ApiLogReadFileFailed , ApiLogFolderNotExist , ApiLogGetStatusError , SystemError = 0x00000500, SystemIsNoRunning , SystemInitializationNotDone ,
EngineNotStartedInSpecifiedTime , EngineNotStoppedInSpecifiedTime , CommNotStartedInSpecifiedTime , CommNotStoppedInSpecifiedTime , ModuleIsNotLoaded , StartCommunicationError , DeviceIsNotInUse , SetDeviceEventFailed ,
ResetDeviceEventFailed , WaitForDeviceEventFailed , Reserved = 0x00000600, CommNotStarted , CommNotStopped , VersionCheckError , CallbackFuncError , CallbackFuncTimeOut , CallbackFuncInvalidState , CallbackFuncInvalidMode ,
MissingRequiredRtdll , BusyReceivingAnotherAPICommand , NotIdleState , AxisOutOfRange , AxisCountOutOfRange , DuplicateAxis , IOAddressOutOfRange , IOSizeOutOfRange , ChannelOutOfRange , ChannelUninitialized , ChannelInUse ,
ArgumentOutOfRange , ArgumentIsNull , PrevSettingsBeingApplied , ParamOutOfRange , IDOutOfRange , IDNotDefined , ResourceInUse , FileOperationFailed , StartingPreviousCommand , StringConversionError , NoMotion , ServoOffline , ServoOff ,
AxisAmpAlarm , AxisSoftLimit , AxisNearLimit , AxisExternalLimit , AxisHardLimit , UserMemoryAddressOutOfRange , UserMemorySizeOutOfRange , InvalidCommandProcessingMode , InterruptMismatch , ErrorCodeNotDefined , BufferTooSmall ,
RequestedBufferTooLarge , RequestedBufferTooSmall , ModuleIDOutOfRange , UpdatesListUninitialized , UpdatesListDoesNotMatchInstalledUpdates , UpdatesListTimeout , ChannelCountOutOfRange , UnknownError }

## Enumerator documentation

Enumerator: wmx3Api::LogErrorCode::LogTimeIsZero
Description: Specified logging time is zero.

Enumerator: wmx3Api::LogErrorCode::LogBufferIsNotOpened
Description: The log buffer memory for the specified channel is not opened.

Enumerator: wmx3Api::LogErrorCode::LogBufferAlreadyOpened
Description: The log buffer memory for the specified channel is already opened.

Enumerator: wmx3Api::LogErrorCode::LogBufferAlreadyClosed
Description: The log buffer memory for the specified channel is already closed.

Enumerator: wmx3Api::LogErrorCode::LogBufferOpenFailed
Description: Failed to open log buffer memory.

Enumerator: wmx3Api::LogErrorCode::LogBufferIsNull
Description: The log buffer is a null address.

Enumerator: wmx3Api::LogErrorCode::LockLogBufferFailed
Description: Failed to obtain lock for the log buffer.

Enumerator: wmx3Api::LogErrorCode::SetLogIsNotFinished
Description: SetLog is not finished for the specified channel.

Enumerator: wmx3Api::LogErrorCode::LogBufferDataNotFound
Description: Log buffer data was not found.

Enumerator: wmx3Api::LogErrorCode::CurrentlyCollectingLogData
Description: Currently collecting log data.

Enumerator: wmx3Api::LogErrorCode::CurrentlyNotCollectingLogData
Description: Currently not collecting log data.

Enumerator: wmx3Api::LogErrorCode::LengthOutOfRange
Description: Length is out of range.

Enumerator: wmx3Api::LogErrorCode::FilePathStringTooLarge
Description: File path string generated from specified parameters is too large.

Enumerator: wmx3Api::LogErrorCode::FileNameNotSpecified
Description: File name string is not specified.

Enumerator: wmx3Api::LogErrorCode::FileDirectoryNotSpecified
Description: File directory string is not specified.

Enumerator: wmx3Api::LogErrorCode::PrecisionOutOfRange
Description: Precision is out of range.

Enumerator: wmx3Api::LogErrorCode::InvalidFilePath
Description: File path is invalid.

Enumerator: wmx3Api::LogErrorCode::TriggerEventCountOutOfRange
Description: Trigger event count is out of range.

Enumerator: wmx3Api::LogErrorCode::TriggerEventIDOutOfRange
Description: One or more trigger event IDs out of range.

Enumerator: wmx3Api::LogErrorCode::SamplingPeriodOutOfRange
Description: Sampling period is out of range.

Enumerator: wmx3Api::LogErrorCode::MaxLogFileCountSetButNotMaxLogFileSize
Description: Max log file count is set, but not the max log file size.

Enumerator: wmx3Api::LogErrorCode::IOFormatCountOutOfRange
Description: IO format count is out of range.

Enumerator: wmx3Api::LogErrorCode::UserMemoryFormatCountOutOfRange
Description: User memory format count is out of range.

Enumerator: wmx3Api::LogErrorCode::DataSourceModuleNotLoaded
Description: Module containing the source data is not loaded.

Enumerator: wmx3Api::LogErrorCode::NoMoreLogData
Description: There is no more log data.
