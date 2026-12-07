# wmx3Api::PMMotionErrorCode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::PMMotionErrorCode
- PMMotionErrorCode
- PMErrorCode
- AxisIsOffline
- AxisIsNotServoOn
- AxisIsInUse
- PPModeNotSupported
- PVModeNotSupported
- TQModeNotSupported
- HMModeNotSupported
- InvalidProfileSetting

Source pages:
- classwmx3_api_1_1_p_m_motion_error_code.html
- classwmx3_api_1_1_p_m_motion_error_code.html
- classwmx3_api_1_1_p_m_motion_error_code.html

Enum values:
- wmx3Api::PMMotionErrorCode::PMErrorCode
- wmx3Api::PMMotionErrorCode::AxisIsOffline
- wmx3Api::PMMotionErrorCode::AxisIsNotServoOn
- wmx3Api::PMMotionErrorCode::AxisIsInUse
- wmx3Api::PMMotionErrorCode::PPModeNotSupported
- wmx3Api::PMMotionErrorCode::PVModeNotSupported
- wmx3Api::PMMotionErrorCode::TQModeNotSupported
- wmx3Api::PMMotionErrorCode::HMModeNotSupported
- wmx3Api::PMMotionErrorCode::InvalidProfileSetting

## Overview

This enumerator class enumerates the WMX3 PM motion library error codes.

Inheritance diagram for PMMotionErrorCode:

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

Enumerator: wmx3Api::PMMotionErrorCode::PMErrorCode
Description: General PM motion error.

Enumerator: wmx3Api::PMMotionErrorCode::AxisIsOffline
Description: Axis is offline.

Enumerator: wmx3Api::PMMotionErrorCode::AxisIsNotServoOn
Description: Axis is not servo on.

Enumerator: wmx3Api::PMMotionErrorCode::AxisIsInUse
Description: Axis is in use for other operation.

Enumerator: wmx3Api::PMMotionErrorCode::PPModeNotSupported
Description: PP mode is not supported by this axis.

Enumerator: wmx3Api::PMMotionErrorCode::PVModeNotSupported
Description: PV mode is not supported by this axis.

Enumerator: wmx3Api::PMMotionErrorCode::TQModeNotSupported
Description: TQ mode is not supported by this axis.

Enumerator: wmx3Api::PMMotionErrorCode::HMModeNotSupported
Description: HM mode is not supported by this axis.

Enumerator: wmx3Api::PMMotionErrorCode::InvalidProfileSetting
Description: Invalid profile setting.
