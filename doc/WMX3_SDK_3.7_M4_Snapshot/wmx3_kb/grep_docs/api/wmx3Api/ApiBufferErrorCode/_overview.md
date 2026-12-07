# wmx3Api::ApiBufferErrorCode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferErrorCode
- ApiBufferErrorCode
- OverMaxLevel
- InvalidLevel
- InvalidBuffControl
- InvalidWatchTriggerRoutineChannel
- WatchTriggerRoutineChannelSameAsExecChannel
- RewindFailedFirstCommandOverwritten
- AlreadyRecordingForSpecifiedChannel
- NotRecording
- RequestModeChangeTimeout

Source pages:
- classwmx3_api_1_1_api_buffer_error_code.html
- classwmx3_api_1_1_api_buffer_error_code.html
- classwmx3_api_1_1_api_buffer_error_code.html

Enum values:
- wmx3Api::ApiBufferErrorCode::OverMaxLevel
- wmx3Api::ApiBufferErrorCode::InvalidLevel
- wmx3Api::ApiBufferErrorCode::InvalidBuffControl
- wmx3Api::ApiBufferErrorCode::InvalidWatchTriggerRoutineChannel
- wmx3Api::ApiBufferErrorCode::WatchTriggerRoutineChannelSameAsExecChannel
- wmx3Api::ApiBufferErrorCode::RewindFailedFirstCommandOverwritten
- wmx3Api::ApiBufferErrorCode::AlreadyRecordingForSpecifiedChannel
- wmx3Api::ApiBufferErrorCode::NotRecording
- wmx3Api::ApiBufferErrorCode::RequestModeChangeTimeout

## Overview

This enumerator class enumerates the WMX3 API buffer library error codes.

Inheritance diagram for ApiBufferErrorCode:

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

Enumerator: wmx3Api::ApiBufferErrorCode::OverMaxLevel
Description: Maximum nesting level exceeded.

Enumerator: wmx3Api::ApiBufferErrorCode::InvalidLevel
Description: Invalid nesting level. Verify that flow control operations are added to the buffer in the correct order.

Enumerator: wmx3Api::ApiBufferErrorCode::InvalidBuffControl
Description: Invalid control for API buffer. API buffer function cannot be used.

Enumerator: wmx3Api::ApiBufferErrorCode::InvalidWatchTriggerRoutineChannel
Description: Watch trigger routine channel is out of range.

Enumerator: wmx3Api::ApiBufferErrorCode::WatchTriggerRoutineChannelSameAsExecChannel
Description: Watch trigger routine channel cannot be the same as the execution channel.

Enumerator: wmx3Api::ApiBufferErrorCode::RewindFailedFirstCommandOverwritten
Description: Failed to rewind. The first command in the buffer was overwritten.

Enumerator: wmx3Api::ApiBufferErrorCode::AlreadyRecordingForSpecifiedChannel
Description: Already recording API functions for specified channel.

Enumerator: wmx3Api::ApiBufferErrorCode::NotRecording
Description: Not recording API functions.

Enumerator: wmx3Api::ApiBufferErrorCode::RequestModeChangeTimeout
Description: Mode change request timed out.
