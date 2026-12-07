# wmx3Api::CompensationErrorCode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CompensationErrorCode
- CompensationErrorCode
- PitchErrorCompensationIsEnabled
- PitchErrorCompensationIsDisabled
- PitchErrorCompensationDataIsNotSet
- BacklashCompensationIsEnabled
- BacklashCompensationIsDisabled
- PitchCountOutOfRange
- PitchOriginIndexOutOfRange
- PitchIntervalOutOfRange
- EdgeDropoffDistanceOutOfRange
- CompensationAxisNotPosMode
- ReferenceAxisNotPosMode
- NotUsingPitchIntervalMode
- NotUsingFreePositionMode
- PitchPositionRangeTooLarge
- PitchPositionNotInAscendingOrder

Source pages:
- classwmx3_api_1_1_compensation_error_code.html
- classwmx3_api_1_1_compensation_error_code.html
- classwmx3_api_1_1_compensation_error_code.html

Enum values:
- wmx3Api::CompensationErrorCode::PitchErrorCompensationIsEnabled
- wmx3Api::CompensationErrorCode::PitchErrorCompensationIsDisabled
- wmx3Api::CompensationErrorCode::PitchErrorCompensationDataIsNotSet
- wmx3Api::CompensationErrorCode::BacklashCompensationIsEnabled
- wmx3Api::CompensationErrorCode::BacklashCompensationIsDisabled
- wmx3Api::CompensationErrorCode::PitchCountOutOfRange
- wmx3Api::CompensationErrorCode::PitchOriginIndexOutOfRange
- wmx3Api::CompensationErrorCode::PitchIntervalOutOfRange
- wmx3Api::CompensationErrorCode::EdgeDropoffDistanceOutOfRange
- wmx3Api::CompensationErrorCode::CompensationAxisNotPosMode
- wmx3Api::CompensationErrorCode::ReferenceAxisNotPosMode
- wmx3Api::CompensationErrorCode::NotUsingPitchIntervalMode
- wmx3Api::CompensationErrorCode::NotUsingFreePositionMode
- wmx3Api::CompensationErrorCode::PitchPositionRangeTooLarge
- wmx3Api::CompensationErrorCode::PitchPositionNotInAscendingOrder

## Overview

This enumerator class enumerates the WMX3 compensation library error codes.

Inheritance diagram for CompensationErrorCode:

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

Enumerator: wmx3Api::CompensationErrorCode::PitchErrorCompensationIsEnabled
Description: Pitch error compensation is enabled.

Enumerator: wmx3Api::CompensationErrorCode::PitchErrorCompensationIsDisabled
Description: Pitch error compensation is disabled.

Enumerator: wmx3Api::CompensationErrorCode::PitchErrorCompensationDataIsNotSet
Description: Pitch error compensation data is not set.

Enumerator: wmx3Api::CompensationErrorCode::BacklashCompensationIsEnabled
Description: Backlash compensation is enabled.

Enumerator: wmx3Api::CompensationErrorCode::BacklashCompensationIsDisabled
Description: Backlash compensation is disabled.

Enumerator: wmx3Api::CompensationErrorCode::PitchCountOutOfRange
Description: Pitch count is out of range.

Enumerator: wmx3Api::CompensationErrorCode::PitchOriginIndexOutOfRange
Description: Pitch origin index is out of range.

Enumerator: wmx3Api::CompensationErrorCode::PitchIntervalOutOfRange
Description: Pitch interval is out of range.

Enumerator: wmx3Api::CompensationErrorCode::EdgeDropoffDistanceOutOfRange
Description: Edge dropoff distance is out of range.

Enumerator: wmx3Api::CompensationErrorCode::CompensationAxisNotPosMode
Description: Compensation axis is not in position mode.

Enumerator: wmx3Api::CompensationErrorCode::ReferenceAxisNotPosMode
Description: Reference axis is not in position mode.

Enumerator: wmx3Api::CompensationErrorCode::NotUsingPitchIntervalMode
Description: Not using pitch interval mode.

Enumerator: wmx3Api::CompensationErrorCode::NotUsingFreePositionMode
Description: Not using free position mode.

Enumerator: wmx3Api::CompensationErrorCode::PitchPositionRangeTooLarge
Description: Pitch position range too large.

Enumerator: wmx3Api::CompensationErrorCode::PitchPositionNotInAscendingOrder
Description: Pitch position not in ascending order.
