# wmx3Api::CyclicBufferErrorCode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CyclicBufferErrorCode
- CyclicBufferErrorCode
- CreateBufferFailed
- BufferIsNull
- OpenBufferError
- BufferIsNotOpened
- BufferSizeIsNotEnough
- LockBufferFailed
- BufferAlreadyOpened

Source pages:
- classwmx3_api_1_1_cyclic_buffer_error_code.html
- classwmx3_api_1_1_cyclic_buffer_error_code.html
- classwmx3_api_1_1_cyclic_buffer_error_code.html

Enum values:
- wmx3Api::CyclicBufferErrorCode::CreateBufferFailed
- wmx3Api::CyclicBufferErrorCode::BufferIsNull
- wmx3Api::CyclicBufferErrorCode::OpenBufferError
- wmx3Api::CyclicBufferErrorCode::BufferIsNotOpened
- wmx3Api::CyclicBufferErrorCode::BufferSizeIsNotEnough
- wmx3Api::CyclicBufferErrorCode::LockBufferFailed
- wmx3Api::CyclicBufferErrorCode::BufferAlreadyOpened

## Overview

This enumerator class enumerates the WMX3 cyclic buffer library error codes.

Inheritance diagram for CyclicBufferErrorCode:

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

Enumerator: wmx3Api::CyclicBufferErrorCode::CreateBufferFailed
Description: Failed to create buffer memory.

Enumerator: wmx3Api::CyclicBufferErrorCode::BufferIsNull
Description: Buffer is null.

Enumerator: wmx3Api::CyclicBufferErrorCode::OpenBufferError
Description: Failed to open buffer memory.

Enumerator: wmx3Api::CyclicBufferErrorCode::BufferIsNotOpened
Description: Buffer memory is not opened.

Enumerator: wmx3Api::CyclicBufferErrorCode::BufferSizeIsNotEnough
Description: Buffer memory size is too small.

Enumerator: wmx3Api::CyclicBufferErrorCode::LockBufferFailed
Description: Failed to obtain lock for buffer memory.

Enumerator: wmx3Api::CyclicBufferErrorCode::BufferAlreadyOpened
Description: Buffer memory is already opened.
