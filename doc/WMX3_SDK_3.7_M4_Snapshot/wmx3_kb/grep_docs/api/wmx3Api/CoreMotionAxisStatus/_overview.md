# wmx3Api::CoreMotionAxisStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionAxisStatus
- CoreMotionAxisStatus
- servoOn
- servoOffline
- ampAlarm
- ampAlarmCode
- masterAxis
- secondMasterAxis
- posCmd
- actualPos
- compPosCmd
- compActualPos
- syncPosCmd
- syncActualPos
- encoderCommand
- encoderFeedback
- accumulatedEncoderFeedback
- velocityCmd
- actualVelocity
- velocityLag
- torqueCmd
- actualTorque
- actualFollowingError
- compensation
- axisSupportedFunction
- opState
- detailOpState
- axisCommandMode
- axisCommandModeFeedback
- axisSyncMode
- syncOffset
- syncPhaseOffset
- syncGearRatio
- profileTotalMilliseconds
- profileAccMilliseconds
- profileCruiseMilliseconds
- profileDecMilliseconds
- profileRemainingMilliseconds
- profileCompletedMilliseconds
- profileTargetPos
- profileTotalDistance
- profileRemainingDistance
- profileCompletedDistance
- intplVelocity
- intplSegment
- followingErrorAlarm
- commandReady
- waitingForTrigger
- motionPaused
- motionComplete
- execSuperimposedMotion
- cmdAcc
- accFlag
- decFlag
- inPos
- inPos2
- inPos3
- inPos4
- inPos5
- cmdDistributionEnd
- posSet
- delayedPosSet
- cmdDistributionEndDelayedPosSetDiff
- positiveLS
- negativeLS
- nearPositiveLS
- nearNegativeLS
- externalPositiveLS
- externalNegativeLS
- positiveSoftLimit
- negativeSoftLimit
- homeState
- homeError
- homeOffset
- homeSwitch
- homeDone
- homePaused
- cmdPosToFbPosFlag
- singleTurnCounter
- userOffset
- userOffsetPosCmd
- userOffsetActualPos
- userVelocityOffset
- userTorqueOffset
- vibrationPosMin
- vibrationPosMax
- vibrationPosAvg
- vibrationVelMin
- vibrationVelMax
- vibrationVelAvg
- vibrationTrqMin
- vibrationTrqMax
- vibrationTrqAvg

Source pages:
- classwmx3_api_1_1_core_motion_axis_status.html
- classwmx3_api_1_1_core_motion_axis_status.html
- classwmx3_api_1_1_core_motion_axis_status.html

Qualified members:
- wmx3Api::CoreMotionAxisStatus::servoOn :: bool servoOn
- wmx3Api::CoreMotionAxisStatus::servoOffline :: bool servoOffline
- wmx3Api::CoreMotionAxisStatus::ampAlarm :: bool ampAlarm
- wmx3Api::CoreMotionAxisStatus::ampAlarmCode :: int ampAlarmCode
- wmx3Api::CoreMotionAxisStatus::masterAxis :: int masterAxis
- wmx3Api::CoreMotionAxisStatus::secondMasterAxis :: int secondMasterAxis
- wmx3Api::CoreMotionAxisStatus::posCmd :: double posCmd
- wmx3Api::CoreMotionAxisStatus::actualPos :: double actualPos
- wmx3Api::CoreMotionAxisStatus::compPosCmd :: double compPosCmd
- wmx3Api::CoreMotionAxisStatus::compActualPos :: double compActualPos
- wmx3Api::CoreMotionAxisStatus::syncPosCmd :: double syncPosCmd
- wmx3Api::CoreMotionAxisStatus::syncActualPos :: double syncActualPos
- wmx3Api::CoreMotionAxisStatus::encoderCommand :: int encoderCommand
- wmx3Api::CoreMotionAxisStatus::encoderFeedback :: int encoderFeedback
- wmx3Api::CoreMotionAxisStatus::accumulatedEncoderFeedback :: long long accumulatedEncoderFeedback
- wmx3Api::CoreMotionAxisStatus::velocityCmd :: double velocityCmd
- wmx3Api::CoreMotionAxisStatus::actualVelocity :: double actualVelocity
- wmx3Api::CoreMotionAxisStatus::velocityLag :: double velocityLag
- wmx3Api::CoreMotionAxisStatus::torqueCmd :: double torqueCmd
- wmx3Api::CoreMotionAxisStatus::actualTorque :: double actualTorque
- wmx3Api::CoreMotionAxisStatus::actualFollowingError :: double actualFollowingError
- wmx3Api::CoreMotionAxisStatus::compensation :: AxisCompensation compensation
- wmx3Api::CoreMotionAxisStatus::axisSupportedFunction :: AxisSupportedFunction axisSupportedFunction
- wmx3Api::CoreMotionAxisStatus::opState :: OperationState::T opState
- wmx3Api::CoreMotionAxisStatus::detailOpState :: DetailOperationState::T detailOpState
- wmx3Api::CoreMotionAxisStatus::axisCommandMode :: AxisCommandMode::T axisCommandMode
- wmx3Api::CoreMotionAxisStatus::axisCommandModeFeedback :: AxisCommandMode::T axisCommandModeFeedback
- wmx3Api::CoreMotionAxisStatus::axisSyncMode :: AxisSyncMode::T axisSyncMode
- wmx3Api::CoreMotionAxisStatus::syncOffset :: double syncOffset
- wmx3Api::CoreMotionAxisStatus::syncPhaseOffset :: double syncPhaseOffset
- wmx3Api::CoreMotionAxisStatus::syncGearRatio :: double syncGearRatio
- wmx3Api::CoreMotionAxisStatus::profileTotalMilliseconds :: double profileTotalMilliseconds
- wmx3Api::CoreMotionAxisStatus::profileAccMilliseconds :: double profileAccMilliseconds
- wmx3Api::CoreMotionAxisStatus::profileCruiseMilliseconds :: double profileCruiseMilliseconds
- wmx3Api::CoreMotionAxisStatus::profileDecMilliseconds :: double profileDecMilliseconds
- wmx3Api::CoreMotionAxisStatus::profileRemainingMilliseconds :: double profileRemainingMilliseconds
- wmx3Api::CoreMotionAxisStatus::profileCompletedMilliseconds :: double profileCompletedMilliseconds
- wmx3Api::CoreMotionAxisStatus::profileTargetPos :: double profileTargetPos
- wmx3Api::CoreMotionAxisStatus::profileTotalDistance :: double profileTotalDistance
- wmx3Api::CoreMotionAxisStatus::profileRemainingDistance :: double profileRemainingDistance
- wmx3Api::CoreMotionAxisStatus::profileCompletedDistance :: double profileCompletedDistance
- wmx3Api::CoreMotionAxisStatus::intplVelocity :: double intplVelocity
- wmx3Api::CoreMotionAxisStatus::intplSegment :: int intplSegment
- wmx3Api::CoreMotionAxisStatus::followingErrorAlarm :: bool followingErrorAlarm
- wmx3Api::CoreMotionAxisStatus::commandReady :: bool commandReady
- wmx3Api::CoreMotionAxisStatus::waitingForTrigger :: bool waitingForTrigger
- wmx3Api::CoreMotionAxisStatus::motionPaused :: bool motionPaused
- wmx3Api::CoreMotionAxisStatus::motionComplete :: bool motionComplete
- wmx3Api::CoreMotionAxisStatus::execSuperimposedMotion :: bool execSuperimposedMotion
- wmx3Api::CoreMotionAxisStatus::cmdAcc :: double cmdAcc
- wmx3Api::CoreMotionAxisStatus::accFlag :: bool accFlag
- wmx3Api::CoreMotionAxisStatus::decFlag :: bool decFlag
- wmx3Api::CoreMotionAxisStatus::inPos :: bool inPos
- wmx3Api::CoreMotionAxisStatus::inPos2 :: bool inPos2
- wmx3Api::CoreMotionAxisStatus::inPos3 :: bool inPos3
- wmx3Api::CoreMotionAxisStatus::inPos4 :: bool inPos4
- wmx3Api::CoreMotionAxisStatus::inPos5 :: bool inPos5
- wmx3Api::CoreMotionAxisStatus::cmdDistributionEnd :: bool cmdDistributionEnd
- wmx3Api::CoreMotionAxisStatus::posSet :: bool posSet
- wmx3Api::CoreMotionAxisStatus::delayedPosSet :: bool delayedPosSet
- wmx3Api::CoreMotionAxisStatus::cmdDistributionEndDelayedPosSetDiff :: unsigned int cmdDistributionEndDelayedPosSetDiff
- wmx3Api::CoreMotionAxisStatus::positiveLS :: bool positiveLS
- wmx3Api::CoreMotionAxisStatus::negativeLS :: bool negativeLS
- wmx3Api::CoreMotionAxisStatus::nearPositiveLS :: bool nearPositiveLS
- wmx3Api::CoreMotionAxisStatus::nearNegativeLS :: bool nearNegativeLS
- wmx3Api::CoreMotionAxisStatus::externalPositiveLS :: bool externalPositiveLS
- wmx3Api::CoreMotionAxisStatus::externalNegativeLS :: bool externalNegativeLS
- wmx3Api::CoreMotionAxisStatus::positiveSoftLimit :: bool positiveSoftLimit
- wmx3Api::CoreMotionAxisStatus::negativeSoftLimit :: bool negativeSoftLimit
- wmx3Api::CoreMotionAxisStatus::homeState :: HomeState::T homeState
- wmx3Api::CoreMotionAxisStatus::homeError :: HomeError::T homeError
- wmx3Api::CoreMotionAxisStatus::homeOffset :: double homeOffset
- wmx3Api::CoreMotionAxisStatus::homeSwitch :: bool homeSwitch
- wmx3Api::CoreMotionAxisStatus::homeDone :: bool homeDone
- wmx3Api::CoreMotionAxisStatus::homePaused :: bool homePaused
- wmx3Api::CoreMotionAxisStatus::cmdPosToFbPosFlag :: bool cmdPosToFbPosFlag
- wmx3Api::CoreMotionAxisStatus::singleTurnCounter :: unsigned int singleTurnCounter
- wmx3Api::CoreMotionAxisStatus::userOffset :: double userOffset
- wmx3Api::CoreMotionAxisStatus::userOffsetPosCmd :: double userOffsetPosCmd
- wmx3Api::CoreMotionAxisStatus::userOffsetActualPos :: double userOffsetActualPos
- wmx3Api::CoreMotionAxisStatus::userVelocityOffset :: double userVelocityOffset
- wmx3Api::CoreMotionAxisStatus::userTorqueOffset :: double userTorqueOffset
- wmx3Api::CoreMotionAxisStatus::vibrationPosMin :: double vibrationPosMin
- wmx3Api::CoreMotionAxisStatus::vibrationPosMax :: double vibrationPosMax
- wmx3Api::CoreMotionAxisStatus::vibrationPosAvg :: double vibrationPosAvg
- wmx3Api::CoreMotionAxisStatus::vibrationVelMin :: double vibrationVelMin
- wmx3Api::CoreMotionAxisStatus::vibrationVelMax :: double vibrationVelMax
- wmx3Api::CoreMotionAxisStatus::vibrationVelAvg :: double vibrationVelAvg
- wmx3Api::CoreMotionAxisStatus::vibrationTrqMin :: double vibrationTrqMin
- wmx3Api::CoreMotionAxisStatus::vibrationTrqMax :: double vibrationTrqMax
- wmx3Api::CoreMotionAxisStatus::vibrationTrqAvg :: double vibrationTrqAvg

## Overview

This class contains axis status data. See Axis Status for a description of each status.

## Data members

Part: 1/2

Data member: bool servoOn
Description: See Servo On .

Data member: bool servoOffline
Description: See Servo Offline .

Data member: bool ampAlarm
Description: See Amp Alarm .

Data member: int ampAlarmCode
Description: See Amp Alarm Code .

Data member: int masterAxis
Description: See Master Axis .

Data member: int secondMasterAxis
Description: See Second Master Axis .

Data member: double posCmd
Description: See Pos Cmd .

Data member: double actualPos
Description: See Actual Pos .

Data member: double compPosCmd
Description: See Comp Pos Cmd .

Data member: double compActualPos
Description: See Comp Actual Pos .

Data member: double syncPosCmd
Description: See Sync Pos Cmd .

Data member: double syncActualPos
Description: See Sync Actual Pos .

Data member: int encoderCommand
Description: See Encoder Command .

Data member: int encoderFeedback
Description: See Encoder Feedback .

Data member: long long accumulatedEncoderFeedback
Description: See Accumulated Encoder Feedback .

Data member: double velocityCmd
Description: See Velocity Cmd .

Data member: double actualVelocity
Description: See Actual Velocity .

Data member: double velocityLag
Description: See Velocity Lag .

Data member: double torqueCmd
Description: See Torque Cmd .

Data member: double actualTorque
Description: See Actual Torque .

Data member: double actualFollowingError
Description: See Actual Following Error .

Data member: AxisCompensation compensation
Description: See Compensation .

Data member: AxisSupportedFunction axisSupportedFunction
Description: See Axis Supported Function .

Data member: OperationState::T opState
Description: See Op State .

Data member: DetailOperationState::T detailOpState
Description: See Detail Op State .

Data member: AxisCommandMode::T axisCommandMode
Description: See Axis Command Mode .

Data member: AxisCommandMode::T axisCommandModeFeedback
Description: See Axis Command Mode Feedback .

Data member: AxisSyncMode::T axisSyncMode
Description: See Axis Sync Mode .

Data member: double syncOffset
Description: See Sync Offset .

Data member: double syncPhaseOffset
Description: See Sync Phase Offset .

Data member: double syncGearRatio
Description: See Sync Gear Ratio .

Data member: double profileTotalMilliseconds
Description: See Profile Total Milliseconds .

Data member: double profileAccMilliseconds
Description: See Profile Acc Milliseconds .

Data member: double profileCruiseMilliseconds
Description: See Profile Cruise Milliseconds .

Data member: double profileDecMilliseconds
Description: See Profile Dec Milliseconds .

Data member: double profileRemainingMilliseconds
Description: See Profile Remaining Milliseconds .

Data member: double profileCompletedMilliseconds
Description: See Profile Completed Milliseconds .

Data member: double profileTargetPos
Description: See Profile Target Pos .

Data member: double profileTotalDistance
Description: See Profile Total Distance .

Data member: double profileRemainingDistance
Description: See Profile Remaining Distance .

Data member: double profileCompletedDistance
Description: See Profile Completed Distance .

Data member: double intplVelocity
Description: See Intpl Velocity .

Data member: int intplSegment
Description: See Intpl Segment .

Data member: bool followingErrorAlarm
Description: See Following Error Alarm .

Data member: bool commandReady
Description: See Command Ready .

Data member: bool waitingForTrigger
Description: See Waiting for Trigger .

Data member: bool motionPaused
Description: See Motion Paused .

Data member: bool motionComplete
Description: See Motion Complete .

Data member: bool execSuperimposedMotion
Description: See Exec Superimposed Motion .

Data member: double cmdAcc
Description: See Cmd Acc .

Data member: bool accFlag
Description: See Acc Flag .

Data member: bool decFlag
Description: See Dec Flag .

Data member: bool inPos
Description: See In Pos .

Data member: bool inPos2
Description: See In Pos 2 .

Data member: bool inPos3
Description: See In Pos 3 .

Data member: bool inPos4
Description: See In Pos 4 .

Data member: bool inPos5
Description: See In Pos 5 .

Part: 2/2

Data member: bool cmdDistributionEnd
Description: See Cmd Distribution End .

Data member: bool posSet
Description: See Pos Set .

Data member: bool delayedPosSet
Description: See Delayed Pos Set .

Data member: unsigned int cmdDistributionEndDelayedPosSetDiff
Description: See Cmd Distribution End Delayed Pos Set Diff .

Data member: bool positiveLS
Description: See Positive LS .

Data member: bool negativeLS
Description: See Negative LS .

Data member: bool nearPositiveLS
Description: See Near Positive LS .

Data member: bool nearNegativeLS
Description: See Near Negative LS .

Data member: bool externalPositiveLS
Description: See External Positive LS .

Data member: bool externalNegativeLS
Description: See External Negative LS .

Data member: bool positiveSoftLimit
Description: See Positive Soft Limit .

Data member: bool negativeSoftLimit
Description: See Negative Soft Limit .

Data member: HomeState::T homeState
Description: See Home State .

Data member: HomeError::T homeError
Description: See Home Error .

Data member: double homeOffset
Description: See Home Offset .

Data member: bool homeSwitch
Description: See Home Switch .

Data member: bool homeDone
Description: See Home Done .

Data member: bool homePaused
Description: See Home Paused .

Data member: bool cmdPosToFbPosFlag
Description: See Cmd Pos To Fb Pos Flag .

Data member: unsigned int singleTurnCounter
Description: See Single Turn Counter .

Data member: double userOffset
Description: See User Offset .

Data member: double userOffsetPosCmd
Description: See User Offset Pos Cmd .

Data member: double userOffsetActualPos
Description: See User Offset Actual Pos .

Data member: double userVelocityOffset
Description: See User Velocity Offset .

Data member: double userTorqueOffset
Description: See User Torque Offset .

Data member: double vibrationPosMin
Description: See Vibration Pos Min .

Data member: double vibrationPosMax
Description: See Vibration Pos Max .

Data member: double vibrationPosAvg
Description: See Vibration Pos Average .

Data member: double vibrationVelMin
Description: See Vibration Vel Min .

Data member: double vibrationVelMax
Description: See Vibration Vel Max .

Data member: double vibrationVelAvg
Description: See Vibration Vel Average .

Data member: double vibrationTrqMin
Description: See Vibration Trq Min .

Data member: double vibrationTrqMax
Description: See Vibration Trq Max .

Data member: double vibrationTrqAvg
Description: See Vibration Trq Average .
