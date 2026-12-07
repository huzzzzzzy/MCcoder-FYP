# wmx3Api::AdvancedMotionErrorCode

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvancedMotionErrorCode
- AdvancedMotionErrorCode
- PositionNotOnPath
- SplineModeNotSupported
- SplineStartingPositionNotCurrentPosition
- PathInterpolationChannelNotCleared
- PathInterpolationConfigurationNotSet
- PathInterpolationAxesHaveBeenMoved
- PathInterpolationAbnormalStop
- NotConstLinearVelocitySlave
- ConstLinearVelocityMinRTooSmall
- ConstLinearVelocityPositiveMaxRTooSmall
- ConstLinearVelocityNegativeMaxRTooSmall
- InvalidCurrentVelocity
- MasterPositionNotAscendingOrder
- PositionNotWithinSingleTurnEncoderCount
- TimeBetweenPointsTooClose
- TotalTimeTooSmall
- DimensionOutOfRange
- PointCountBelowMinimum
- L1ArgumentOutOfRange
- L2ArgumentOutOfRange
- LdirArgumentOutOfRange
- RzeroArgumentOutOfRange
- RspanArgumentOutOfRange
- L1ArgumentGreaterThanL2
- SlaveCurrentPositionNotInRange
- OutputCountOutOfRange
- OutputPointNotFound
- ConfigurationNotSet
- SegmentTypeNotSupported
- AngleCorrectionProfileArgumentOutOfRange
- AxisNotExecutingPathIntpl
- AxisNotExecutingPathIntpl3D
- VelocityMultiplierOutOfRange
- NoCommandsInBuffer
- DancerControlDerivativeSamplesOutOfRange
- DancerControlIntegralTimeOutOfRange
- DancerControlInputMinMaxDifferenceOutOfRange
- FirstPointTimeNotZero
- SmoothRatioOutOfRange
- TwoLinkMotionTypeOutOfRange
- OutputIOAddressOutOfRange
- OutputPointOutOfRange
- TotalDistanceBelowMinimum
- DistanceBetweenPointsTooClose
- AuxiliaryAxisOutOfRange
- AuxiliaryAxisCountOutOfRange
- NumCommandsOutOfRange

Source pages:
- classwmx3_api_1_1_advanced_motion_error_code.html
- classwmx3_api_1_1_advanced_motion_error_code.html
- classwmx3_api_1_1_advanced_motion_error_code.html
- classwmx3_api_1_1_advanced_motion_error_code.html
- classwmx3_api_1_1_advanced_motion_error_code.html

Enum values:
- wmx3Api::AdvancedMotionErrorCode::PositionNotOnPath
- wmx3Api::AdvancedMotionErrorCode::SplineModeNotSupported
- wmx3Api::AdvancedMotionErrorCode::SplineStartingPositionNotCurrentPosition
- wmx3Api::AdvancedMotionErrorCode::PathInterpolationChannelNotCleared
- wmx3Api::AdvancedMotionErrorCode::PathInterpolationConfigurationNotSet
- wmx3Api::AdvancedMotionErrorCode::PathInterpolationAxesHaveBeenMoved
- wmx3Api::AdvancedMotionErrorCode::PathInterpolationAbnormalStop
- wmx3Api::AdvancedMotionErrorCode::NotConstLinearVelocitySlave
- wmx3Api::AdvancedMotionErrorCode::ConstLinearVelocityMinRTooSmall
- wmx3Api::AdvancedMotionErrorCode::ConstLinearVelocityPositiveMaxRTooSmall
- wmx3Api::AdvancedMotionErrorCode::ConstLinearVelocityNegativeMaxRTooSmall
- wmx3Api::AdvancedMotionErrorCode::InvalidCurrentVelocity
- wmx3Api::AdvancedMotionErrorCode::MasterPositionNotAscendingOrder
- wmx3Api::AdvancedMotionErrorCode::PositionNotWithinSingleTurnEncoderCount
- wmx3Api::AdvancedMotionErrorCode::TimeBetweenPointsTooClose
- wmx3Api::AdvancedMotionErrorCode::TotalTimeTooSmall
- wmx3Api::AdvancedMotionErrorCode::DimensionOutOfRange
- wmx3Api::AdvancedMotionErrorCode::PointCountBelowMinimum
- wmx3Api::AdvancedMotionErrorCode::L1ArgumentOutOfRange
- wmx3Api::AdvancedMotionErrorCode::L2ArgumentOutOfRange
- wmx3Api::AdvancedMotionErrorCode::LdirArgumentOutOfRange
- wmx3Api::AdvancedMotionErrorCode::RzeroArgumentOutOfRange
- wmx3Api::AdvancedMotionErrorCode::RspanArgumentOutOfRange
- wmx3Api::AdvancedMotionErrorCode::L1ArgumentGreaterThanL2
- wmx3Api::AdvancedMotionErrorCode::SlaveCurrentPositionNotInRange
- wmx3Api::AdvancedMotionErrorCode::OutputCountOutOfRange
- wmx3Api::AdvancedMotionErrorCode::OutputPointNotFound
- wmx3Api::AdvancedMotionErrorCode::ConfigurationNotSet
- wmx3Api::AdvancedMotionErrorCode::SegmentTypeNotSupported
- wmx3Api::AdvancedMotionErrorCode::AngleCorrectionProfileArgumentOutOfRange
- wmx3Api::AdvancedMotionErrorCode::AxisNotExecutingPathIntpl
- wmx3Api::AdvancedMotionErrorCode::AxisNotExecutingPathIntpl3D
- wmx3Api::AdvancedMotionErrorCode::VelocityMultiplierOutOfRange
- wmx3Api::AdvancedMotionErrorCode::NoCommandsInBuffer
- wmx3Api::AdvancedMotionErrorCode::DancerControlDerivativeSamplesOutOfRange
- wmx3Api::AdvancedMotionErrorCode::DancerControlIntegralTimeOutOfRange
- wmx3Api::AdvancedMotionErrorCode::DancerControlInputMinMaxDifferenceOutOfRange
- wmx3Api::AdvancedMotionErrorCode::FirstPointTimeNotZero
- wmx3Api::AdvancedMotionErrorCode::SmoothRatioOutOfRange
- wmx3Api::AdvancedMotionErrorCode::TwoLinkMotionTypeOutOfRange
- wmx3Api::AdvancedMotionErrorCode::OutputIOAddressOutOfRange
- wmx3Api::AdvancedMotionErrorCode::OutputPointOutOfRange
- wmx3Api::AdvancedMotionErrorCode::TotalDistanceBelowMinimum
- wmx3Api::AdvancedMotionErrorCode::DistanceBetweenPointsTooClose
- wmx3Api::AdvancedMotionErrorCode::AuxiliaryAxisOutOfRange
- wmx3Api::AdvancedMotionErrorCode::AuxiliaryAxisCountOutOfRange
- wmx3Api::AdvancedMotionErrorCode::NumCommandsOutOfRange

## Overview

This enumerator class enumerates the WMX3 advanced motion library error codes.

Inheritance diagram for AdvancedMotionErrorCode:

## Data members

Part: 1/2

Data member: enum { ParameterSettingsInvalid = 0x00010000, ServoOnError , SyncAxisSingleTurnMismatch , PositionNotPassed , NotPausedDuringHoming , OpenWaitEventError , ParameterFileParseError , SyncGroupIDOutOfRange ,
SyncGroupMasterAxisUndefined , ReferenceAxisOfActiveCompensation , CurrentEmergencyStopLevelIsHigher , AcyclicStatusError , AxisExecutingPhaseShift , AxisSettingSyncGearRatio , NotSynchronizedToSpecifiedMasterAxis ,
OpenWaitSharedMemoryError , WaitEngineError , IsSyncSlave , IsSyncMaster , IsCombineSyncMaster , NotServoOn , NotIdleOrPosState , NotPosState , NotIdleOrJogState , NotIdleOrVelocityState , NotIdleOrIntplState , NotIdleOrPosOrJogState ,
NotPosOrJogOrVelocityState , NotJogState , NotTorqueState , NotIdleOrTorqueState , NotIdleOrSyncState , NotECAMState , NotDancerControlState , NotIdleOrDancerControlState , NotPosMode , NotVelocityMode , NotTrqMode , NotPosOrVelocityMode ,
NotSyncSlave , NotHomeState , AxisNotPaused , AxisArgumentOutOfRange , ProfileArgumentOutOfRange , PositionArgumentOutOfRange , VelocityArgumentOutOfRange , AccArgumentOutOfRange , DecArgumentOutOfRange , JerkAccArgumentOutOfRange ,
JerkDecArgumentOutOfRange , JerkAccRatioArgumentOutOfRange , JerkDecRatioArgumentOutOfRange , StartingVelocityArgumentOutOfRange , EndVelocityArgumentOutOfRange , SecondVelocityArgumentOutOfRange , RunTimeArgumentOutOfRange ,
TimeArgumentOutOfRange , TriggerTypeArgumentOutOfRange , TriggerAxisArgumentOutOfRange , TriggerValueArgumentOutOfRange , TriggerTypeNotSupported , AccDecCouldNotBeCalculated , NoFreeVirtualAxis , NoFreeVirtualAxisAddlData ,
AxisNotSingleTurn , AxisIsSingleTurn , ProfileErrorOnTargetPos , ProfileUsageError , ProfileAccelerationIsInvalid , ProfileDecelerationIsInvalid , ProfileJerkIsInvalid , ProfileVelocityIsInvalid , ProfileNullCalculation , ProfileNoMotion ,
ProfileUserRangeIsInvalid , OtherProfileError , ProfileUnknownError , ProfileSetupFailed , ProfileCancelOvertravel , PointCountOutOfRange , WaitTimeout , ProfileTypeNotSupported , AxisMismatch , NoRotationalMotion , DeviceIDError ,
InvalidAxis , ChannelExecutingCommands , ChannelIsNotExecutingCommands , ChannelNotEnoughSpace , ChannelIsStopping , ChannelIsNotStopped , ChannelBufferMemoryNotAllocated , ChannelBufferMemoryAlreadyAllocated ,
ChannelBufferMemoryFailedToAllocate , ProcessingOverride , CircularInterpolationArgumentOutOfRange , EmergencyStopSignalOn , SyncGroupDoesNotContainAxis , SyncGroupParameterOutOfRange , CurrentAxisCommandModeNotSupported ,
MasterAxisOutOfRange , SlaveAxisOutOfRange , SlaveAxisCountOutOfRange , EnabledArgumentOutOfRange , MovingAverageTimeArgumentOutOfRange , NumEventsOutOfRange , RegisterNumberOutOfRange , SyncGearRatioOutOfRange , PosChangePerCycleOutOfRange
, MaxTorqueLimitOutOfRange , TorqueArgumentOutOfRange , MaxMotorSpeedOutOfRange , RampCycleTimeOutOfRange , RampRateOutOfRange , CircularInterpolationTypeOutOfRange , CircularInterpolationCenterPosTooCloseToInitialPos ,
CircularInterpolationEndPosTooCloseToInitialPos , CircularInterpolationThroughPosTooCloseToInitialPos , CircularInterpolationThroughPosTooCloseToEndPos , CircularInterpolationPathGenerationError , HelicalInterpolationTypeOutOfRange ,
HelicalInterpolationCenterPosTooCloseToInitialPos , HelicalInterpolationPathGenerationError , AxisCommandModeOutOfRange , ZPulseDetectionUnsupported , TouchProbeDetectionUnsupported , HomeSwitchDetectionUnsupported ,
LimitSwitchDetectionUnsupported , PointTimeOutOfRange , PointTimeNotIncreasing }

Part: 2/2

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

Enumerator: wmx3Api::AdvancedMotionErrorCode::PositionNotOnPath
Description: Specified position not found on path.

Enumerator: wmx3Api::AdvancedMotionErrorCode::SplineModeNotSupported
Description: Specified spline mode not supported by this function.

Enumerator: wmx3Api::AdvancedMotionErrorCode::SplineStartingPositionNotCurrentPosition
Description: Spline starting position is not equal to current position.

Enumerator: wmx3Api::AdvancedMotionErrorCode::PathInterpolationChannelNotCleared
Description: Path interpolation channel must be cleared before this function can execute.

Enumerator: wmx3Api::AdvancedMotionErrorCode::PathInterpolationConfigurationNotSet
Description: Path interpolation channel configuration must be set before adding commands.

Enumerator: wmx3Api::AdvancedMotionErrorCode::PathInterpolationAxesHaveBeenMoved
Description: Path interpolation axes have been moved after stopping or adding commands.

Enumerator: wmx3Api::AdvancedMotionErrorCode::PathInterpolationAbnormalStop
Description: Path interpolation was stopped abnormally. The path data must be cleared.

Enumerator: wmx3Api::AdvancedMotionErrorCode::NotConstLinearVelocitySlave
Description: One or more axes are not constant linear velocity slave axes.

Enumerator: wmx3Api::AdvancedMotionErrorCode::ConstLinearVelocityMinRTooSmall
Description: Constant linear velocity min radius parameter too small.

Enumerator: wmx3Api::AdvancedMotionErrorCode::ConstLinearVelocityPositiveMaxRTooSmall
Description: Constant linear velocity positive max radius parameter too small.

Enumerator: wmx3Api::AdvancedMotionErrorCode::ConstLinearVelocityNegativeMaxRTooSmall
Description: Constant linear velocity negative max radius parameter too small.

Enumerator: wmx3Api::AdvancedMotionErrorCode::InvalidCurrentVelocity
Description: Invalid current velocity.

Enumerator: wmx3Api::AdvancedMotionErrorCode::MasterPositionNotAscendingOrder
Description: Master axis positions not in ascending order.

Enumerator: wmx3Api::AdvancedMotionErrorCode::PositionNotWithinSingleTurnEncoderCount
Description: Position is not within the single turn encoder count range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::TimeBetweenPointsTooClose
Description: The time between one or more pairs of points are too close.

Enumerator: wmx3Api::AdvancedMotionErrorCode::TotalTimeTooSmall
Description: The total time of the motion is too small.

Enumerator: wmx3Api::AdvancedMotionErrorCode::DimensionOutOfRange
Description: Dimension argument is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::PointCountBelowMinimum
Description: Point count is below the minimum allowed value.

Enumerator: wmx3Api::AdvancedMotionErrorCode::L1ArgumentOutOfRange
Description: L1 argument is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::L2ArgumentOutOfRange
Description: L2 argument is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::LdirArgumentOutOfRange
Description: Ldir argument is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::RzeroArgumentOutOfRange
Description: Rzero argument is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::RspanArgumentOutOfRange
Description: Rspan argument is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::L1ArgumentGreaterThanL2
Description: L1 argument is greater than L2.

Enumerator: wmx3Api::AdvancedMotionErrorCode::SlaveCurrentPositionNotInRange
Description: Slave current position not in range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::OutputCountOutOfRange
Description: Output count not in range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::OutputPointNotFound
Description: Output point not found.

Enumerator: wmx3Api::AdvancedMotionErrorCode::ConfigurationNotSet
Description: Configuration not set.

Enumerator: wmx3Api::AdvancedMotionErrorCode::SegmentTypeNotSupported
Description: Specified segment type is not supported.

Part: 2/2

Enumerator: wmx3Api::AdvancedMotionErrorCode::AngleCorrectionProfileArgumentOutOfRange
Description: One or more angle correction profile parameters out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::AxisNotExecutingPathIntpl
Description: Axis is not executing path interpolation.

Enumerator: wmx3Api::AdvancedMotionErrorCode::AxisNotExecutingPathIntpl3D
Description: Axis is not executing 3D path interpolation.

Enumerator: wmx3Api::AdvancedMotionErrorCode::VelocityMultiplierOutOfRange
Description: Velocity multiplier argument is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::NoCommandsInBuffer
Description: No commands have been added to the buffer.

Enumerator: wmx3Api::AdvancedMotionErrorCode::DancerControlDerivativeSamplesOutOfRange
Description: Dancer control derivative sample count is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::DancerControlIntegralTimeOutOfRange
Description: Dancer control integral time is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::DancerControlInputMinMaxDifferenceOutOfRange
Description: Dancer control difference between input min and input max is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::FirstPointTimeNotZero
Description: The time of the first point is not zero.

Enumerator: wmx3Api::AdvancedMotionErrorCode::SmoothRatioOutOfRange
Description: Smooth ratio is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::TwoLinkMotionTypeOutOfRange
Description: Two link motion type is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::OutputIOAddressOutOfRange
Description: One or more output IO addresses out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::OutputPointOutOfRange
Description: One or more output trigger points out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::TotalDistanceBelowMinimum
Description: Total commanded distance is below the minimum.

Enumerator: wmx3Api::AdvancedMotionErrorCode::DistanceBetweenPointsTooClose
Description: The distances between one or more pairs of points are too close.

Enumerator: wmx3Api::AdvancedMotionErrorCode::AuxiliaryAxisOutOfRange
Description: Auxiliary axis is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::AuxiliaryAxisCountOutOfRange
Description: Auxiliary axis count is out of range.

Enumerator: wmx3Api::AdvancedMotionErrorCode::NumCommandsOutOfRange
Description: Number of commands is out of range.
