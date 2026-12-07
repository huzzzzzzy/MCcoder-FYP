# wmx3Api::ecApi::EcErrorCode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::ecApi
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcErrorCode
- EcErrorCode
- EcError
- ScanNetworkFailed
- HotconnectFailed
- SharedMemoryNull
- SlaveStateChangeError
- SlaveStateBelowPreop
- SlaveInvalidAddressingMode
- SlaveInEmergencyState
- SlaveMailboxInUse
- SlaveSdoDownloadError
- SlaveSdoUploadError
- SlaveSdoInfoGetODListError
- SlaveSdoInfoGetODError
- SlaveSdoInfoGetEDError
- SlaveActualSizeLargerThanBufferSize
- SlaveRegWriteError
- SlaveRegReadError
- SlaveSIIWriteError
- SlaveSIIWriteFailedToSetChecksum
- SlaveSIIReadError
- SlavePdoReadWriteNotAllowed
- SlavePdoReadWriteTimeout
- SlavePdoNotMapped
- SlaveTxPdoWriteNotAllowed
- SlaveFoENotInBootState
- SlaveFoEFileOpenError
- SlaveFoEReadError
- SlaveFoEWriteError
- SlaveFoEFilePathTooLong
- SlaveFoEFileNameTooLong
- SlaveAoEReadError
- SlaveAoEWriteError
- SlaveSoEReadError
- SlaveSoEWriteError
- SlaveVoEReadError
- SlaveVoEWriteError
- AxisNotServoOn
- NotInPPMode
- NotInHMMode
- NotInPVMode
- NotInTQMode
- PdoNotMapped
- SlaveNotSupportVirtualSerial
- OpenComFailed
- CreateComProcessThreadFailed

Source pages:
- classwmx3_api_1_1ec_api_1_1_ec_error_code.html
- classwmx3_api_1_1ec_api_1_1_ec_error_code.html
- classwmx3_api_1_1ec_api_1_1_ec_error_code.html
- classwmx3_api_1_1ec_api_1_1_ec_error_code.html

Enum values:
- wmx3Api::ecApi::EcErrorCode::EcError
- wmx3Api::ecApi::EcErrorCode::ScanNetworkFailed
- wmx3Api::ecApi::EcErrorCode::HotconnectFailed
- wmx3Api::ecApi::EcErrorCode::SharedMemoryNull
- wmx3Api::ecApi::EcErrorCode::SlaveStateChangeError
- wmx3Api::ecApi::EcErrorCode::SlaveStateBelowPreop
- wmx3Api::ecApi::EcErrorCode::SlaveInvalidAddressingMode
- wmx3Api::ecApi::EcErrorCode::SlaveInEmergencyState
- wmx3Api::ecApi::EcErrorCode::SlaveMailboxInUse
- wmx3Api::ecApi::EcErrorCode::SlaveSdoDownloadError
- wmx3Api::ecApi::EcErrorCode::SlaveSdoUploadError
- wmx3Api::ecApi::EcErrorCode::SlaveSdoInfoGetODListError
- wmx3Api::ecApi::EcErrorCode::SlaveSdoInfoGetODError
- wmx3Api::ecApi::EcErrorCode::SlaveSdoInfoGetEDError
- wmx3Api::ecApi::EcErrorCode::SlaveActualSizeLargerThanBufferSize
- wmx3Api::ecApi::EcErrorCode::SlaveRegWriteError
- wmx3Api::ecApi::EcErrorCode::SlaveRegReadError
- wmx3Api::ecApi::EcErrorCode::SlaveSIIWriteError
- wmx3Api::ecApi::EcErrorCode::SlaveSIIWriteFailedToSetChecksum
- wmx3Api::ecApi::EcErrorCode::SlaveSIIReadError
- wmx3Api::ecApi::EcErrorCode::SlavePdoReadWriteNotAllowed
- wmx3Api::ecApi::EcErrorCode::SlavePdoReadWriteTimeout
- wmx3Api::ecApi::EcErrorCode::SlavePdoNotMapped
- wmx3Api::ecApi::EcErrorCode::SlaveTxPdoWriteNotAllowed
- wmx3Api::ecApi::EcErrorCode::SlaveFoENotInBootState
- wmx3Api::ecApi::EcErrorCode::SlaveFoEFileOpenError
- wmx3Api::ecApi::EcErrorCode::SlaveFoEReadError
- wmx3Api::ecApi::EcErrorCode::SlaveFoEWriteError
- wmx3Api::ecApi::EcErrorCode::SlaveFoEFilePathTooLong
- wmx3Api::ecApi::EcErrorCode::SlaveFoEFileNameTooLong
- wmx3Api::ecApi::EcErrorCode::SlaveAoEReadError
- wmx3Api::ecApi::EcErrorCode::SlaveAoEWriteError
- wmx3Api::ecApi::EcErrorCode::SlaveSoEReadError
- wmx3Api::ecApi::EcErrorCode::SlaveSoEWriteError
- wmx3Api::ecApi::EcErrorCode::SlaveVoEReadError
- wmx3Api::ecApi::EcErrorCode::SlaveVoEWriteError
- wmx3Api::ecApi::EcErrorCode::AxisNotServoOn
- wmx3Api::ecApi::EcErrorCode::NotInPPMode
- wmx3Api::ecApi::EcErrorCode::NotInHMMode
- wmx3Api::ecApi::EcErrorCode::NotInPVMode
- wmx3Api::ecApi::EcErrorCode::NotInTQMode
- wmx3Api::ecApi::EcErrorCode::PdoNotMapped
- wmx3Api::ecApi::EcErrorCode::SlaveNotSupportVirtualSerial
- wmx3Api::ecApi::EcErrorCode::OpenComFailed
- wmx3Api::ecApi::EcErrorCode::CreateComProcessThreadFailed

## Overview

This enumerator class enumerates the Ec library error codes.

Inheritance diagram for EcErrorCode:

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

Part: 1/2

Enumerator: wmx3Api::ecApi::EcErrorCode::EcError
Description: Ec error.

Enumerator: wmx3Api::ecApi::EcErrorCode::ScanNetworkFailed
Description: Failed to scan network.

Enumerator: wmx3Api::ecApi::EcErrorCode::HotconnectFailed
Description: Failed to start hot connect.

Enumerator: wmx3Api::ecApi::EcErrorCode::SharedMemoryNull
Description: Shared Memory is null.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveStateChangeError
Description: Failed to change slave state.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveStateBelowPreop
Description: Slave state is below preop.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveInvalidAddressingMode
Description: Slave is in an invalid addressing mode.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveInEmergencyState
Description: Slave is in emergency state.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveMailboxInUse
Description: Mailbox of slave is being used.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveSdoDownloadError
Description: Failed to download SDO.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveSdoUploadError
Description: Failed to upload SDO.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveSdoInfoGetODListError
Description: Failed to get SDO OD list.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveSdoInfoGetODError
Description: Failed to get SDO OD.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveSdoInfoGetEDError
Description: Failed to get SDO ED.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveActualSizeLargerThanBufferSize
Description: Actual returned size is larger than the input buffer size.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveRegWriteError
Description: Failed to write register.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveRegReadError
Description: Failed to read register.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveSIIWriteError
Description: Failed to write SII EEPROM.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveSIIWriteFailedToSetChecksum
Description: Failed to set checksum when write SII EEPROM configuration area.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveSIIReadError
Description: Failed to read SII EEPROM.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlavePdoReadWriteNotAllowed
Description: PDO read is not allowed.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlavePdoReadWriteTimeout
Description: Read PDO timeout.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlavePdoNotMapped
Description: PDO is not mapped.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveTxPdoWriteNotAllowed
Description: PDO write is not allowed.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveFoENotInBootState
Description: Try to do FoE operation not in boot state.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveFoEFileOpenError
Description: Failed to open FoE file.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveFoEReadError
Description: Failed to read FoE file.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveFoEWriteError
Description: Failed to write FoE file.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveFoEFilePathTooLong
Description: FoE file path is too long.

Part: 2/2

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveFoEFileNameTooLong
Description: FoE file name is too long.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveAoEReadError
Description: Failed to read AoE data.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveAoEWriteError
Description: Failed to write AoE data.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveSoEReadError
Description: Failed to read SoE data.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveSoEWriteError
Description: Failed to write SoE data.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveVoEReadError
Description: Failed to read VoE data.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveVoEWriteError
Description: Failed to write VoE data.

Enumerator: wmx3Api::ecApi::EcErrorCode::AxisNotServoOn
Description: Axis is not servo on.

Enumerator: wmx3Api::ecApi::EcErrorCode::NotInPPMode
Description: Axis is not in PP mode.

Enumerator: wmx3Api::ecApi::EcErrorCode::NotInHMMode
Description: Axis is not in HM mode.

Enumerator: wmx3Api::ecApi::EcErrorCode::NotInPVMode
Description: Axis is not in PV mode.

Enumerator: wmx3Api::ecApi::EcErrorCode::NotInTQMode
Description: Axis is not in TQ mode.

Enumerator: wmx3Api::ecApi::EcErrorCode::PdoNotMapped
Description: Requested PDO is not mapped.

Enumerator: wmx3Api::ecApi::EcErrorCode::SlaveNotSupportVirtualSerial
Description: Specified slave does not support virtual serial communication.

Enumerator: wmx3Api::ecApi::EcErrorCode::OpenComFailed
Description: Failed to open COM port.

Enumerator: wmx3Api::ecApi::EcErrorCode::CreateComProcessThreadFailed
Description: Failed to create thread for COM process.
