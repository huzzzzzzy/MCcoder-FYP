# Axis Status

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Status > Axis Status
Scope: programming
Source: _w_m_x_d_o_c__s_t_a_t_u_s__a_x_i_s.html

## Axis Status

Part: 1/14

This page contains explanations for the following statuses that apply to individual axes:

Servo On Servo Offline Amp Alarm Amp Alarm Code Master Axis Second Master Axis Pos Cmd Actual Pos Comp Pos Cmd Comp Actual Pos Sync Pos Cmd Sync Actual Pos Encoder Command Encoder Feedback Accumulated Encoder Feedback Velocity Cmd Actual
Velocity Velocity Lag Torque Cmd Actual Torque Actual Following Error Compensation / Pitch Error Compensation Compensation / Pitch Error Compensation 2D Compensation / Backlash Compensation Compensation / Total Pos Compensation Axis
Supported Function / Pos Feedback Support Axis Supported Function / Pos Command Support Axis Supported Function / Velocity Feedback Support Axis Supported Function / Velocity Command Support Axis Supported Function / Velocity Offset Support
Axis Supported Function / Trq Feedback Support Axis Supported Function / Trq Command Support Axis Supported Function / Max Trq Limit Support Axis Supported Function / Positive Trq Limit Support Axis Supported Function / Negative Trq Limit
Support Axis Supported Function / Max Motor Speed Support Op State Detail Op State Axis Command Mode Axis Command Mode Feedback Axis Sync Mode Sync Offset Sync Phase Offset Sync Gear Ratio Profile Total Milliseconds Profile Acc Milliseconds
Profile Cruise Milliseconds Profile Dec Milliseconds Profile Remaining Milliseconds Profile Completed Milliseconds Profile Target Pos Profile Total Distance Profile Remaining Distance Profile Completed Distance Intpl Velocity Intpl Segment
Following Error Alarm Command Ready Waiting for Trigger Motion Paused Motion Complete Exec Superimposed Motion Cmd Acc Acc Flag Dec Flag In Pos In Pos 2 In Pos 3 In Pos 4 In Pos 5 Cmd Distribution End Pos Set Delayed Pos Set Cmd
Distribution End Delayed Pos Set Diff Positive LS Negative LS Near Positive LS Near Negative LS External Positive LS External Negative LS Positive Soft Limit Negative Soft Limit Home State Home Error Home Offset Home Switch Home Done Home
Paused Cmd Pos To Fb Pos Flag Single Turn Counter User Offset User Offset Pos Cmd User Offset Actual Pos User Velocity Offset User Torque Offset Vibration Pos Min Vibration Pos Max Vibration Pos Average Vibration Vel Min Vibration Vel Max
Vibration Vel Average Vibration Trq Min Vibration Trq Max Vibration Trq Average

Servo On
Variable Name: | servoOn
Type: | bool
Update Timing: | Cyclic

TRUE: The axis servo is on.

FALSE: The axis servo is off.

Servo Offline
Variable Name: | servoOffline
Type: | bool
Update Timing: | Cyclic

TRUE: The axis is offline. The axis servo could not be found in the network, or the axis is not in operational state.

FALSE: The axis is online.

Amp Alarm
Variable Name: | ampAlarm
Type: | bool
Update Timing: | Cyclic

TRUE: The axis encountered an amp alarm.

FALSE: The axis has no amp alarm.

Amp Alarm Code
Variable Name: | ampAlarmCode
Type: | int
Update Timing: | Cyclic

The amp alarm code, if the axis has an amp alarm (if Amp Alarm is TRUE).

Master Axis
Variable Name: | masterAxis
Type: | int
Update Timing: | Acyclic

If this axis is a synchronous control slave axis, this status contains the master axis. Otherwise, this status contains -1.

Second Master Axis
Variable Name: | secondMasterAxis
Type: | int
Update Timing: | Acyclic

If this axis is a combine sync control slave axis, this status contains the second master axis. Otherwise, this status contains -1.

Pos Cmd
Variable Name: | posCmd
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The command position of the axis. For axes in Position Axis Command Mode , the command position is set cyclically by motion commands the axis is executing. For axes in Velocity or Torque Axis Command Mode , the command position is set equal
to Actual Pos every cycle (this prevents the axis from moving suddenly when its mode is changed to Position ).

Actual Pos
Variable Name: | actualPos
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The feedback position of the axis. For this status to return a value, the servo must be configured to return position feedback data. Whether the servo is correctly configured to return position feedback data can be checked with the Pos
Feedback Support status.

Comp Pos Cmd
Variable Name: | compPosCmd
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The command position of the axis after applying compensation offsets.

Comp Actual Pos
Variable Name: | compActualPos
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The feedback position of the axis after applying compensation offsets.

Sync Pos Cmd
Variable Name: | syncPosCmd
Type: | double
Unit: | user unit
Update Timing: | Cyclic

If this axis is a synchronous control slave axis, this status contains the command position after sync offsets are applied. This will shift the slave command position to have the same coordinates as the master axis. This value will normally
contain the same value as the master axis command position. If this axis is not a synchronous control slave axis, this status contains the same value as the command position.

Sync Actual Pos
Variable Name: | syncActualPos
Type: | double
Unit: | user unit
Update Timing: | Cyclic

If this axis is a synchronous control slave axis, this status contains the feedback position after sync offsets are applied. This will shift the slave feedback position to have the same coordinates as the master axis. If synchronization is
perfect, this value will contain the same value as the master axis feedback position. If this axis is not a synchronous control slave axis, this status contains the same value as the feedback position.

Encoder Command
Variable Name: | encoderCommand
Type: | int
Unit: | pulses
Update Timing: | Cyclic

The 32-bit integer command position that is sent to the servo. This command position is the final position command that is sent to the servo, after modifying the command position by the compensation, home offsets, and sync offsets.

Encoder Feedback
Variable Name: | encoderFeedback
Type: | int
Unit: | pulses
Update Timing: | Cyclic

## Axis Status

Part: 2/14

The 32-bit integer feedback position that is received from the servo. This feedback position is the actual position of the servo, without accounting for compensation, home offests, and sync offsets.

Accumulated Encoder Feedback
Variable Name: | accumulatedEncoderFeedback
Type: | long long
Unit: | pulses
Update Timing: | Cyclic

A 64-bit signed integer that contains the accumulated value of the encoder feedback since starting the engine. The difference in the value of the 32-bit Encoder Feedback is calculated every cycle and added to this accumulated sum.

Once the accumulated feedback reaches 2^63 - 1 or -(2^63), it will stop increasing beyond that position. This represents the upper and lower limits of the feedback position that can be calculated for a linear axis (for Single Turn axes,
this value will loop back at Single Turn Encoder Count intervals, so there is no limit).

Velocity Cmd
Variable Name: | velocityCmd
Type: | double
Unit: | user unit / second
Update Timing: | Cyclic

The command velocity of the axis. For axes in Velocity mode, the command velocity is set cyclically by velocity commands the axis is executing. For axes in Position mode, this status returns the instantaneous velocity calculated from the
position commands of this cycle and the previous cycle.

Actual Velocity
Variable Name: | actualVelocity
Type: | double
Unit: | user unit / second
Update Timing: | Cyclic

The feedback velocity of the axis. If the servo is not configured to return velocity feedback data (if the Velocity Feedback Support status is FALSE), or if the Velocity Monitor Source parameter is set to CalculateFromPositionFeedback ,
this status will contain a velocity calculated from the feedback position over several cycles. Otherwise, this status will contain the feedback velocity from the servo drive.

Velocity Lag
Variable Name: | velocityLag
Type: | double
Unit: | user unit / second
Update Timing: | Cyclic

The difference between the command velocity and the feedback velocity. If the servo is not configured to return velocity feedback data (if the Velocity Feedback Support status is FALSE), or if the Velocity Monitor Source parameter is set to
CalculateFromPositionFeedback , a velocity calculated from the feedback position is used in place of the feedback velocity from the servo drive to calculate the velocity lag.

Torque Cmd
Variable Name: | torqueCmd
Type: | double
Unit: | %
Update Timing: | Cyclic

The command torque of the axis. For axes in Torque mode, the command torque is set cyclically by torque commands the axis is executing.

Actual Torque
Variable Name: | actualTorque
Type: | double
Unit: | %
Update Timing: | Cyclic

The feedback torque of the axis. For this status to return a value, the servo must be configured to return torque feedback data. Whether the servo is correctly configured to return torque feedback data can be checked with the Trq Feedback
Support status.

Actual Following Error
Variable Name: | actualFollowingError
Type: | double
Unit: | pulse
Update Timing: | Cyclic

Feedback following error in pulses. For this status to return a value, the servo must be configured to return following error data.

Compensation / Pitch Error Compensation
Variable Name: | pitchErrorCompensation
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The compensation offset currently applied by the pitch error compensation function.

Compensation / Pitch Error Compensation 2D
Variable Name: | pitchErrorCompensation2D
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The compensation offset currently applied by the two-dimensional pitch error compensation function.

Compensation / Backlash Compensation
Variable Name: | backlashCompensation
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The compensation offset currently applied by the backlash compensation function.

Compensation / Total Pos Compensation
Variable Name: | totalPosCompensation
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The total position compensation offset applied by all compensation functions.

Axis Supported Function / Pos Feedback Support
Variable Name: | posFeedbackSupport
Type: | bool
Update Timing: | Cyclic

TRUE: The axis returns position feedback data every cycle. The position feedback data is stored in the Actual Pos status.

FALSE: The axis does not return position feedback data every cycle.

Axis Supported Function / Pos Command Support
Variable Name: | posCommandSupport
Type: | bool
Update Timing: | Cyclic

TRUE: The axis supports receiving position command data every cycle. The Axis Command Mode must be set to Position to execute position command data.

FALSE: The axis does not support receiving position command data every cycle.

Axis Supported Function / Velocity Feedback Support
Variable Name: | velocityFeedbackSupport
Type: | bool
Update Timing: | Cyclic

TRUE: The axis returns velocity feedback data every cycle. The velocity feedback data is stored in the Actual Velocity status.

FALSE: The axis does not return velocity feedback data every cycle.

Axis Supported Function / Velocity Command Support
Variable Name: | velocityCommandSupport
Type: | bool
Update Timing: | Cyclic

TRUE: The axis supports receiving velocity command data every cycle. The Axis Command Mode must be set to Velocity to execute velocity command data.

FALSE: The axis does not support receiving velocity command data every cycle.

Axis Supported Function / Velocity Offset Support
Variable Name: | velocityOffsetSupport
Type: | bool
Update Timing: | Cyclic

TRUE: The axis supports receiving velocity offset data every cycle. The velocity offset data is generated for sync slave axes with the Sync Compensation Mode parameter set to VelocityOffset or SymmetricVelocityOffset and sync master axes
with the Sync Compensation Mode parameter of the slave axis set to SymmetricVelocityOffset .

FALSE: The axis does not support receiving velocity offset data every cycle.

Axis Supported Function / Trq Feedback Support
Variable Name: | trqFeedbackSupport
Type: | bool
Update Timing: | Cyclic

## Axis Status

Part: 3/14

TRUE: The axis returns torque feedback data every cycle. The torque feedback data is stored in the Actual Torque status.

FALSE: The axis does not return torque feedback data every cycle.

Axis Supported Function / Trq Command Support
Variable Name: | trqCommandSupport
Type: | bool
Update Timing: | Cyclic

TRUE: The axis supports receiving torque command data every cycle. The Axis Command Mode must be set to Torque to execute torque command data.

FALSE: The axis does not support receiving torque command data every cycle.

Axis Supported Function / Max Trq Limit Support
Variable Name: | maxTrqLimitSupport
Type: | bool
Update Timing: | Cyclic

TRUE: The axis supports receiving maximum torque limit data every cycle. The maximum torque limit is set by the Max Trq Limit parameter.

FALSE: The axis does not support receiving maximum torque limit data every cycle.

Axis Supported Function / Positive Trq Limit Support
Variable Name: | positiveTrqLimitSupport
Type: | bool
Update Timing: | Cyclic

TRUE: The axis supports receiving positive torque limit data every cycle. The positive torque limit is set by the Positive Trq Limit parameter.

FALSE: The axis does not support receiving positive torque limit data every cycle.

Axis Supported Function / Negative Trq Limit Support
Variable Name: | negativeTrqLimitSupport
Type: | bool
Update Timing: | Cyclic

TRUE: The axis supports receiving negative torque limit data every cycle. The negative torque limit is set by the Negative Trq Limit parameter.

FALSE: The axis does not support receiving negative torque limit data every cycle.

Axis Supported Function / Max Motor Speed Support
Variable Name: | maxMotorSpeedSupport
Type: | bool
Update Timing: | Cyclic

TRUE: The axis supports receiving maximum motor speed data every cycle. The maximum motor speed is set by the Max Motor Speed parameter.

FALSE: The axis does not support receiving maximum motor speed data every cycle.

Op State
Variable Name: | opState
Type: | OperationState
Update Timing: | Acyclic

The operation state of the axis. The operation state shows the type of motion command that the axis is currently executing.

Detail Op State
Variable Name: | detailOpState
Type: | DetailOperationState
Update Timing: | Acyclic

The detailed operation state of the axis. This status is similar to the Op State status, except the states are subdivided into more specific states.

Axis Command Mode
Variable Name: | axisCommandMode
Type: | AxisCommandMode
Update Timing: | Acyclic

The command mode of the axis. The command mode determines whether the axis is executing cyclic position commands, cyclic velocity commands, or cyclic torque commands. This status equals the value set by the Axis Command Mode parameter.

Axis Command Mode Feedback
Variable Name: | axisCommandModeFeedback
Type: | AxisCommandMode
Update Timing: | Cyclic

The feedback from the servo of the current command mode of the axis. When the command mode is changed, the servo may take a few cycles to switch to the new command mode. This status returns the old command mode until the switch is complete.

Axis Sync Mode
Variable Name: | axisSyncMode
Type: | AxisSyncMode
Update Timing: | Acyclic

The sync control mode of the axis. If the axis is not a synchronous control slave axis, the sync control mode is NoSync . If the axis is a sync slave, the sync control mode depends on the Sync Compensation Mode of the axis and whether the
axis has Velocity Offset Support .

Sync Offset
Variable Name: | syncOffset
Type: | double
Unit: | user unit
Update Timing: | Cyclic

If the axis is a synchronous control slave axis, this status contains the sync offset between the master axis and the slave axis. The sync offset is calculated when synchronous control is started as the difference between the master axis
and slave axis command positions. If useMasterFeedback is set, the master feedback position is used instead of the master command position for calculating the sync offset.

Sync Phase Offset
Variable Name: | syncPhaseOffset
Type: | double
Unit: | user unit
Update Timing: | Cyclic

If the axis is a synchronous control slave axis, this status contains the phase offset between the master axis and the slave axis. The phase offset can be modified with functions such as SetAbsoluteSyncPhase and AddRelativeSyncPhase .

Sync Gear Ratio
Variable Name: | syncGearRatio
Type: | double
Unit: | none (ratio)
Update Timing: | Cyclic

If the axis is a synchronous control slave axis, this status contains the sync gear ratio between the master axis and the slave axis. The sync gear ratio can be modified with functions such as SetSyncGearRatio .

Profile Total Milliseconds
Variable Name: | profileTotalMilliseconds
Type: | double
Unit: | milliseconds
Update Timing: | Cyclic

The total time the current motion profile will take to complete.

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

## Axis Status

Part: 4/14

Class | Function | Remarks
Motion | StartPos , StartMov , StartHelicalIntplPos , StartHelicalIntplMov | When the motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the
profile status based on the new profile that is created for the motion command.
StopJogAtPos | The total time to move to the target position is returned.
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, this returns the total time of the override interpolation and the smoothing segment that connects
the two interpolations. For Blending and FastBlending type linear interpolation and circular interpolation overrides, this returns the total time to complete both the override interpolation and the original interpolation. When the motion is
paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the profile status based on the new profile that is created for the motion command.
StartJog | Returns the total time to reach the target velocity.
StartPosToJog , StartMovToJog | After the jog command starts, the total time to reach the target velocity is returned. Before that, 0 is returned.
Velocity | StartVel | Returns the total time to reach the target velocity.
StartPosToVel | After the velocity command starts, the total time to reach the target velocity is returned. Before that, 0 is returned.
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | The Pause , OverridePathIntplVelocityMultiplier , and OverridePathIntpl3DVelocityMultiplier functions will
invalidate this status and stop it from updating until the next motion command.
StartCoordinatedPos | Only the first axis executing the position command will return this status.
StartCSplinePos , StartCSplineMov , StartCBSplinePos , StartCBSplineMov | -

Profile Acc Milliseconds
Variable Name: | profileAccMilliseconds
Type: | double
Unit: | milliseconds
Update Timing: | Cyclic

The total time the current motion profile will spend accelerating.

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

Class | Function | Remarks
Motion | StartPos , StartMov , StartHelicalIntplPos , StartHelicalIntplMov | When the motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the
profile status based on the new profile that is created for the motion command.
StopJogAtPos | The acceleration time to move to the target position is returned.
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, this returns the acceleration time of the override interpolation, but will not count any
acceleration during the smoothing segment. For Blending and FastBlending type linear interpolation and circular interpolation overrides, this returns the acceleration time of the override interpolation. When the motion is paused with the
Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the profile status based on the new profile that is created for the motion command.

Profile Cruise Milliseconds
Variable Name: | profileCruiseMilliseconds
Type: | double
Unit: | milliseconds
Update Timing: | Cyclic

The total time the current motion profile will spend at a constant velocity.

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

Class | Function | Remarks
Motion | StartPos , StartMov , StartHelicalIntplPos , StartHelicalIntplMov | When the motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the
profile status based on the new profile that is created for the motion command.
StopJogAtPos | The constant velocity time to move to the target position is returned.
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, this returns the constant velocity time of the override interpolation, but will not count any
motion during the smoothing segment. For Blending and FastBlending type linear interpolation and circular interpolation overrides, this returns the constant velocity time of the override interpolation. When the motion is paused with the
Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the profile status based on the new profile that is created for the motion command.

Profile Dec Milliseconds
Variable Name: | profileDecMilliseconds
Type: | double
Unit: | milliseconds
Update Timing: | Cyclic

The total time the current motion profile will spend decelerating.

If the motion is an override that causes the axis to change the direction of travel, the time spent decelerating before reversing direction is not included in this value.

## Axis Status

Part: 5/14

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

Class | Function | Remarks
Motion | StartPos , StartMov , StartHelicalIntplPos , StartHelicalIntplMov | When the motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the
profile status based on the new profile that is created for the motion command.
StopJogAtPos | The deceleration time to move to the target position is returned.
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, this returns the deceleration time of the override interpolation, but will not count deceleration
during the smoothing segment. For Blending and FastBlending type linear interpolation and circular interpolation overrides, this returns the deceleration time of the override interpolation. When the motion is paused with the Pause function,
this status will return 0. When the motion is resumed with the Resume function, this status will return the profile status based on the new profile that is created for the motion command.

Profile Remaining Milliseconds
Variable Name: | profileRemainingMilliseconds
Type: | double
Unit: | milliseconds
Update Timing: | Cyclic

The remaining time the current motion profile will take to complete.

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

Class | Function | Remarks
Motion | StartPos , StartMov , StartHelicalIntplPos , StartHelicalIntplMov | When the motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the
profile status based on the new profile that is created for the motion command.
StopJogAtPos | The remaining time to move to the target position is returned.
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, this returns the remaining time of the override interpolation and the smoothing segment that
connects the two interpolations. For Blending and FastBlending type linear interpolation and circular interpolation overrides, this returns the remaining time to complete both the override interpolation and the original interpolation. When
the motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the profile status based on the new profile that is created for the motion command.
StartJog | Returns the remaining time to reach the target velocity.
StartPosToJog , StartMovToJog | After the jog command starts, the remaining time to reach the target velocity is returned. Before that, 0 is returned.
Velocity | StartVel | Returns the remaining time to reach the target velocity.
StartPosToVel | After the velocity command starts, the remaining time to reach the target velocity is returned. Before that, 0 is returned.
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | The Pause , OverridePathIntplVelocityMultiplier , and OverridePathIntpl3DVelocityMultiplier functions will
invalidate this status and stop it from updating until the next motion command.
StartCoordinatedPos | Only the first axis executing the position command will return this status.
StartCSplinePos , StartCSplineMov , StartCBSplinePos , StartCBSplineMov | -

Profile Completed Milliseconds
Variable Name: | profileCompletedMilliseconds
Type: | double
Unit: | milliseconds
Update Timing: | Cyclic

The time that the current motion profile has executed for.

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

## Axis Status

Part: 6/14

Class | Function | Remarks
Motion | StartPos , StartMov , StartHelicalIntplPos , StartHelicalIntplMov | When the motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the
profile status based on the new profile that is created for the motion command.
StopJogAtPos | The completed time of the motion profile to move to the target position is returned.
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, this returns the completed time of the override interpolation and the smoothing segment that
connects the two interpolations. For Blending and FastBlending type linear interpolation and circular interpolation overrides, this returns the completed time of both the override interpolation and the original interpolation. When the
motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the profile status based on the new profile that is created for the motion command.
StartJog | Returns the completed time of the motion profile to reach the target velocity.
StartPosToJog , StartMovToJog | After the jog command starts, the completed time of the motion profile to reach the target velocity is returned. Before that, 0 is returned.
Velocity | StartVel | Returns the completed time of the motion profile to reach the target velocity.
StartPosToVel | After the velocity command starts, the completed time of the motion profile to reach the target velocity is returned. Before that, 0 is returned.
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | The Pause , OverridePathIntplVelocityMultiplier , and OverridePathIntpl3DVelocityMultiplier functions will
invalidate this status and stop it from updating until the next motion command.
StartCoordinatedPos | Only the first axis executing the position command will return this status.
StartCSplinePos , StartCSplineMov , StartCBSplinePos , StartCBSplineMov | -

Profile Target Pos
Variable Name: | profileTargetPos
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The target positon of the current motion profile.

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return the current command position.

Class | Function | Remarks
Motion | StartPos , StartMov , StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov , StartHelicalIntplPos , StartHelicalIntplMov | When the motion is paused with the Pause function, this status will
return the current command position. When the motion is resumed with the Resume function, this status will return the profile status based on the new profile that is created for the motion command.
StopJogAtPos | The target position is returned.
AdvMotion | StartCoordinatedPos | Only the first axis executing the position command will return this status.

Profile Total Distance
Variable Name: | profileTotalDistance
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The total distance that the current motion profile will move. This is equal to the sum of the Profile Remaining Distance and the Profile Completed Distance .

For the motion profiles of interpolation commands, this is the composite distance along the interpolation path.

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

Class | Function | Remarks
Motion | StartPos , StartMov , StartHelicalIntplPos , StartHelicalIntplMov | When the motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the
profile status based on the new profile that is created for the motion command.
StopJogAtPos | The total distance to move to the target position is returned.
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, this returns the total distance of the override interpolation, but not the smoothing segment that
connects the two interpolations. For Blending and FastBlending type linear interpolation and circular interpolation overrides, this returns the total distance of the override interpolation. When the motion is paused with the Pause function,
this status will return 0. When the motion is resumed with the Resume function, this status will return the profile status based on the new profile that is created for the motion command.
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | When the Pause and Resume functions are called, this status will continue to return the total distance of the path
interpolation.
StartCoordinatedPos | Only the first axis executing the position command will return this status.

Profile Remaining Distance
Variable Name: | profileRemainingDistance
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The remaining distance until the current motion profile completes.

For the motion profiles of interpolation commands, this is the composite remaining distance along the interpolation path.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_STAT\_CR\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_CR_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_CR_image0.PNG)

WMXDOC\_FUNC\_STAT\_CR\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_CR\_image1.PNG](../../illustrations/WMXDOC_FUNC_STAT_CR_image1.PNG)](../../illustrations/WMXDOC_FUNC_STAT_CR_image1.PNG)

WMXDOC\_FUNC\_STAT\_CR\_image1.PNG

[![WMXDOC\_FUNC\_STAT\_DPS\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_DPS_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_DPS_image0.PNG)

WMXDOC\_FUNC\_STAT\_DPS\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_ESM\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_ESM_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_ESM_image0.PNG)

WMXDOC\_FUNC\_STAT\_ESM\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_HD\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_HD_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_HD_image0.PNG)

WMXDOC\_FUNC\_STAT\_HD\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_HP\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_HP_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_HP_image0.PNG)

WMXDOC\_FUNC\_STAT\_HP\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_IP\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_IP_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_IP_image0.PNG)

WMXDOC\_FUNC\_STAT\_IP\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_MC\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_MC_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_MC_image0.PNG)

WMXDOC\_FUNC\_STAT\_MC\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_MC\_image1.PNG](../../illustrations/WMXDOC_FUNC_STAT_MC_image1.PNG)](../../illustrations/WMXDOC_FUNC_STAT_MC_image1.PNG)

WMXDOC\_FUNC\_STAT\_MC\_image1.PNG

[![WMXDOC\_FUNC\_STAT\_MP\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_MP_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_MP_image0.PNG)

WMXDOC\_FUNC\_STAT\_MP\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_PS\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_PS_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_PS_image0.PNG)

WMXDOC\_FUNC\_STAT\_PS\_image0.PNG

[![WMXDOC\_FUNC\_STAT\_WFT\_image0.PNG](../../illustrations/WMXDOC_FUNC_STAT_WFT_image0.PNG)](../../illustrations/WMXDOC_FUNC_STAT_WFT_image0.PNG)

WMXDOC\_FUNC\_STAT\_WFT\_image0.PNG
