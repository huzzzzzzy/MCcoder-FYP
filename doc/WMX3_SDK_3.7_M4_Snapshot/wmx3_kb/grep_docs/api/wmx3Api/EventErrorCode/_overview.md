# wmx3Api::EventErrorCode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::EventErrorCode
- EventErrorCode
- MaxEventDefinitionsDefined
- MaxEventInputsDefined
- MaxEventOutputsDefined
- MaxEventBitArrayUsed
- IDOutOfRange
- IDNotDefined
- IDBusyUpdating
- ChannelUninitialized
- IDInUse
- HardTouchProbeChannelOutOfRange
- EventInDataSizeOutOfRange
- EventOutDataSizeOutOfRange
- EventConfigureOfModuleDataSizeOutOfRange
- EventNotDefined
- EventInputModuleIdNotMatched
- EventOutputModuleIdNotMatched
- EventInputDataAllocateFailed
- EventOutputDataAllocateFailed
- GetFunctionDoesNotMatchSetFunction
- ChannelEnabled
- InterruptIdForActiveChannelError
- InvalidModuleID
- EventIsEnabled
- EventIsClearing
- SourceTypeOutOfRange
- PointCountOutOfRange
- IntervalOutOfRange

Source pages:
- classwmx3_api_1_1_event_error_code.html
- classwmx3_api_1_1_event_error_code.html
- classwmx3_api_1_1_event_error_code.html

Enum values:
- wmx3Api::EventErrorCode::MaxEventDefinitionsDefined
- wmx3Api::EventErrorCode::MaxEventInputsDefined
- wmx3Api::EventErrorCode::MaxEventOutputsDefined
- wmx3Api::EventErrorCode::MaxEventBitArrayUsed
- wmx3Api::EventErrorCode::IDOutOfRange
- wmx3Api::EventErrorCode::IDNotDefined
- wmx3Api::EventErrorCode::IDBusyUpdating
- wmx3Api::EventErrorCode::ChannelUninitialized
- wmx3Api::EventErrorCode::IDInUse
- wmx3Api::EventErrorCode::HardTouchProbeChannelOutOfRange
- wmx3Api::EventErrorCode::EventInDataSizeOutOfRange
- wmx3Api::EventErrorCode::EventOutDataSizeOutOfRange
- wmx3Api::EventErrorCode::EventConfigureOfModuleDataSizeOutOfRange
- wmx3Api::EventErrorCode::EventNotDefined
- wmx3Api::EventErrorCode::EventInputModuleIdNotMatched
- wmx3Api::EventErrorCode::EventOutputModuleIdNotMatched
- wmx3Api::EventErrorCode::EventInputDataAllocateFailed
- wmx3Api::EventErrorCode::EventOutputDataAllocateFailed
- wmx3Api::EventErrorCode::GetFunctionDoesNotMatchSetFunction
- wmx3Api::EventErrorCode::ChannelEnabled
- wmx3Api::EventErrorCode::InterruptIdForActiveChannelError
- wmx3Api::EventErrorCode::InvalidModuleID
- wmx3Api::EventErrorCode::EventIsEnabled
- wmx3Api::EventErrorCode::EventIsClearing
- wmx3Api::EventErrorCode::SourceTypeOutOfRange
- wmx3Api::EventErrorCode::PointCountOutOfRange
- wmx3Api::EventErrorCode::IntervalOutOfRange

## Overview

This enumerator class enumerates the WMX3 event library error codes.

Inheritance diagram for EventErrorCode:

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

Enumerator: wmx3Api::EventErrorCode::MaxEventDefinitionsDefined
Description: Maximum number of events defined.

Enumerator: wmx3Api::EventErrorCode::MaxEventInputsDefined
Description: Maximum number of event input conditions defined.

Enumerator: wmx3Api::EventErrorCode::MaxEventOutputsDefined
Description: Maximum number of event output actions defined.

Enumerator: wmx3Api::EventErrorCode::MaxEventBitArrayUsed
Description: Internal array fully occupied by event definitions.

Enumerator: wmx3Api::EventErrorCode::IDOutOfRange
Description: Event ID is out of range.

Enumerator: wmx3Api::EventErrorCode::IDNotDefined
Description: Event with specified ID is not defined.

Enumerator: wmx3Api::EventErrorCode::IDBusyUpdating
Description: Event with specified ID is currently being modified by another function.

Enumerator: wmx3Api::EventErrorCode::ChannelUninitialized
Description: Channel is not initialized.

Enumerator: wmx3Api::EventErrorCode::IDInUse
Description: Event ID is in use by an existing event.

Enumerator: wmx3Api::EventErrorCode::HardTouchProbeChannelOutOfRange
Description: Hard Touch Probe Channel value should be 0 or 1.

Enumerator: wmx3Api::EventErrorCode::EventInDataSizeOutOfRange
Description: Event input data size is out of range.

Enumerator: wmx3Api::EventErrorCode::EventOutDataSizeOutOfRange
Description: Event output data size is out of range.

Enumerator: wmx3Api::EventErrorCode::EventConfigureOfModuleDataSizeOutOfRange
Description: Event set data size is out of range.

Enumerator: wmx3Api::EventErrorCode::EventNotDefined
Description: Event is not defined.

Enumerator: wmx3Api::EventErrorCode::EventInputModuleIdNotMatched
Description: Event input data module id is not matched.

Enumerator: wmx3Api::EventErrorCode::EventOutputModuleIdNotMatched
Description: Event output data module id is not matched.

Enumerator: wmx3Api::EventErrorCode::EventInputDataAllocateFailed
Description: Failed to allocate event input data.

Enumerator: wmx3Api::EventErrorCode::EventOutputDataAllocateFailed
Description: Failed to allocate event output data.

Enumerator: wmx3Api::EventErrorCode::GetFunctionDoesNotMatchSetFunction
Description: Get function arguments do not match Set function arguments.

Enumerator: wmx3Api::EventErrorCode::ChannelEnabled
Description: Channel is enabled. Channel must be disabled before calling this function.

Enumerator: wmx3Api::EventErrorCode::InterruptIdForActiveChannelError
Description: Interrupt ID of the active channel is different from that of the given axis.

Enumerator: wmx3Api::EventErrorCode::InvalidModuleID
Description: Module ID is invalid (out of range or no event function defined).

Enumerator: wmx3Api::EventErrorCode::EventIsEnabled
Description: Event is currently enabled. The event must be disabled before calling this function.

Enumerator: wmx3Api::EventErrorCode::EventIsClearing
Description: Event is currently being cleared. Wait until the end of the next communication cycle.

Enumerator: wmx3Api::EventErrorCode::SourceTypeOutOfRange
Description: Source type is out of range.

Enumerator: wmx3Api::EventErrorCode::PointCountOutOfRange
Description: Point count is out of range.

Enumerator: wmx3Api::EventErrorCode::IntervalOutOfRange
Description: Interval is out of range.
