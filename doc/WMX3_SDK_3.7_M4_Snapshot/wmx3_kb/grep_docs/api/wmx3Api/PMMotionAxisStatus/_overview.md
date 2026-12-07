# wmx3Api::PMMotionAxisStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::PMMotionAxisStatus
- PMMotionAxisStatus
- servoOn
- servoOffline
- ampAlarm
- ampAlarmCode
- operationMode
- posCmd
- actualPos
- velocityCmd
- actualVelocity
- torqueCmd
- actualTorque
- followingErrorAlarm
- inPos
- positiveLS
- negativeLS
- homeError
- homeSwitch
- homeDone
- halt

Source pages:
- classwmx3_api_1_1_p_m_motion_axis_status.html
- classwmx3_api_1_1_p_m_motion_axis_status.html

Qualified members:
- wmx3Api::PMMotionAxisStatus::servoOn :: bool servoOn
- wmx3Api::PMMotionAxisStatus::servoOffline :: bool servoOffline
- wmx3Api::PMMotionAxisStatus::ampAlarm :: bool ampAlarm
- wmx3Api::PMMotionAxisStatus::ampAlarmCode :: int ampAlarmCode
- wmx3Api::PMMotionAxisStatus::operationMode :: PMMotionOperationMode::T operationMode
- wmx3Api::PMMotionAxisStatus::posCmd :: long posCmd
- wmx3Api::PMMotionAxisStatus::actualPos :: long actualPos
- wmx3Api::PMMotionAxisStatus::velocityCmd :: long velocityCmd
- wmx3Api::PMMotionAxisStatus::actualVelocity :: long actualVelocity
- wmx3Api::PMMotionAxisStatus::torqueCmd :: long torqueCmd
- wmx3Api::PMMotionAxisStatus::actualTorque :: long actualTorque
- wmx3Api::PMMotionAxisStatus::followingErrorAlarm :: bool followingErrorAlarm
- wmx3Api::PMMotionAxisStatus::inPos :: bool inPos
- wmx3Api::PMMotionAxisStatus::positiveLS :: bool positiveLS
- wmx3Api::PMMotionAxisStatus::negativeLS :: bool negativeLS
- wmx3Api::PMMotionAxisStatus::homeError :: bool homeError
- wmx3Api::PMMotionAxisStatus::homeSwitch :: bool homeSwitch
- wmx3Api::PMMotionAxisStatus::homeDone :: bool homeDone
- wmx3Api::PMMotionAxisStatus::halt :: bool halt

## Overview

This class contains status data of a PM motion axis.

## Data members

Data member: bool servoOn
Description: See Servo On .

Data member: bool servoOffline
Description: See Servo Offline .

Data member: bool ampAlarm
Description: See Amp Alarm .

Data member: int ampAlarmCode
Description: See Amp Alarm Code .

Data member: PMMotionOperationMode::T operationMode
Description: The current operation mode of the axis.

Data member: long posCmd
Description: See Pos Cmd .

Data member: long actualPos
Description: See Actual Pos .

Data member: long velocityCmd
Description: See Velocity Cmd .

Data member: long actualVelocity
Description: See Actual Velocity .

Data member: long torqueCmd
Description: See Torque Cmd .

Data member: long actualTorque
Description: See Actual Torque .

Data member: bool followingErrorAlarm
Description: See Actual Following Error .

Data member: bool inPos
Description: The target reached status from the servo.

Data member: bool positiveLS
Description: See Positive LS .

Data member: bool negativeLS
Description: See Negative LS .

Data member: bool homeError
Description: The homing error status from the servo.

Data member: bool homeSwitch
Description: See Home Switch .

Data member: bool homeDone
Description: The homing attained status from the servo.

Data member: bool halt
Description: The halt signal sent to the servo.
