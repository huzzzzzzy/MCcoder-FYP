# Axis Status

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Status > Axis Status
Scope: programming
Source: _w_m_x_d_o_c__s_t_a_t_u_s__a_x_i_s.html

## Axis Status

Part: 7/14

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

Class | Function | Remarks
Motion | StartPos , StartMov , StartHelicalIntplPos , StartHelicalIntplMov | When the motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the
profile status based on the new profile that is created for the motion command.
StopJogAtPos | The remaining distance to the target position is returned.
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, this returns the distance remaining for the override interpolation, but not the smoothing segment
that connects the two interpolations. For Blending and FastBlending type linear interpolation and circular interpolation overrides, this returns the remaining distance of the override interpolation. When the motion is paused with the Pause
function, this status will return 0. When the motion is resumed with the Resume function, this status will return the profile status based on the new profile that is created for the motion command.
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | When the Pause and Resume functions are called, this status will continue to return the remaining distance of the
path interpolation.
StartCoordinatedPos | Only the first axis executing the position command will return this status.

Profile Completed Distance
Variable Name: | profileCompletedDistance
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The distance moved so far by the current motion profile.

For the motion profiles of interpolation commands, this is the composite distance moved along the interpolation path.

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

Class | Function | Remarks
Motion | StartPos , StartMov , StartHelicalIntplPos , StartHelicalIntplMov | When the motion is paused with the Pause function, this status will return 0. When the motion is resumed with the Resume function, this status will return the
profile status based on the new profile that is created for the motion command.
StopJogAtPos | The completed distance of the motion profile to move to the target position is returned.
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, this returns the distance moved during the override interpolation, but not the smoothing segment
that connects the two interpolations. For Blending and FastBlending type linear interpolation and circular interpolation overrides, this returns the completed distance of the override interpolation. When the motion is paused with the Pause
function, this status will return 0. When the motion is resumed with the Resume function, this status will return the profile status based on the new profile that is created for the motion command.
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | When the Pause and Resume functions are called, this status will continue to return the completed distance of the
path interpolation.
StartCoordinatedPos | Only the first axis executing the position command will return this status.

Intpl Velocity
Variable Name: | intplVelocity
Type: | double
Unit: | user unit / second
Update Timing: | Cyclic

If the axis is executing an interpolation command, this status contains the composite velocity along the interpolation path. All axes executing the same interpolation command will have the same value.

For axes executing Trigger Motion as an override, the profile status of the overridden motion will be returned until the trigger condition is satisfied. If the trigger motion is started from Idle state, the profile status will return 0
until the trigger condition is satisfied.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

Class | Function | Remarks
Motion | StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov , StartHelicalIntplPos , StartHelicalIntplMov | -
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | -
StartCSplinePos , StartCSplineMov , StartCBSplinePos , StartCBSplineMov | Only if the spline type is ProfileSplineCommand . For this spline type, this status will return the current velocity of the motion profile from which the spline is
calculated. This velocity is only roughly equal to the composite velocity along the interpolation path.

Intpl Segment
Variable Name: | intplSegment
Type: | int
Update Timing: | Cyclic

If the axis is executing an interpolation command consiting of several segments (such as path interpolation and spline interpolation), this status contains the index of the currently executing segment.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

## Axis Status

Part: 8/14

Class | Function | Remarks
AdvMotion | StartCSplinePos , StartCSplineMov , StartCBSplinePos , StartCBSplineMov , StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | -

Following Error Alarm
Variable Name: | followingErrorAlarm
Type: | bool
Update Timing: | Cyclic

TRUE: Following error has occurred.

FALSE: Following error has not occurred.

The condition for the following error is configured with the Following Error Type and Velocity Following Error Type parameters.

This status is also turned on when the error configured with the Servo On Following Error parameter occurs.

Command Ready
Variable Name: | commandReady
Type: | bool
Update Timing: | Acyclic

TRUE: The axis is in a state that is able to accept motion commands, including overrides. The types of motion commands that the axis is able to accept depends on the Op State of the axis, and is summarized in the following chart:

Operation State | Allowed motion commands
Idle | Any motion command can be started. (If the Servo On status is TRUE.)
Pos | Override position commands can be started. Only StartPos and StartMov commands can be started, and they may only override other StartPos and StartMov commands.
Jog | Override jog commands can be started. For axes in Position mode, only StartJog commands can be started, and they may only override other StartJog commands. For axes in Velocity command mode, only StartVel commands can be started, and
they may only override other StartVel commands.
Intpl | Override interpolation commands can be started. Only StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , and StartCircularIntplMov commands can be started, and they may only override other StartLinearIntplPos ,
StartLinearIntplMov , StartCircularIntplPos , or StartCircularIntplMov commands.

FALSE: The axis is in a state that is unable to accept motion commands.

Waiting for Trigger
Variable Name: | waitingForTrigger
Type: | bool
Update Timing: | Acyclic

TRUE: The axis is waiting for the trigger condition of a trigger motion to be satisfied. For more information regarding trigger motion, see Trigger Motion .

FALSE: The axis is not waiting for a trigger condition.

Motion Paused
Variable Name: | motionPaused
Type: | bool
Update Timing: | Acyclic

TRUE: The axis motion has been paused by a function such as Pause .

FALSE: The axis motion is not paused, or the axis is not executing motion.

Motion Complete
Variable Name: | motionComplete
Type: | bool
Update Timing: | Acyclic

This status is set to 0 when a new motion command is started. When the motion completes, this status is set to 1 in the same cycle that the operation state ( Op State ) is set to Idle .

The following table lists the API functions that set this status to 0 before the function returns (as long as the API Wait Until Motion Start parameter is set to enabled).

Class | Function
Motion | StartPos , StartMov , StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov , StartHelicalIntplPos , StartHelicalIntplMov , StartVelToPos , StartVelToMov , StartTrqToPos , StartTrqToMov , Pause ,
OverridePos , OverrideMov , OverrideVel , OverrideAcc , OverrideDec , OverrideJerkAcc , OverrideJerkDec , OverrideProfile , StopJogAtPos
AdvMotion | StartCSplinePos , StartCSplineMov , StartCBSplinePos , StartCBSplineMov , StartPVT , StartPT , StartVT , StartAT , StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation ,
StartPathIntplLookahead , StartCoordinatedPos , StartTwoLinkLinearPos , StartTwoLinkLinearMov , StartTwoLinkRotaryPos , StartTwoLinkRotaryMov , StartTwoLinkUntetheredLinearPos , StartTwoLinkUntetheredLinearMov ,
StartTwoLinkUntetheredRotaryPos , StartTwoLinkUntetheredRotaryMov
EventControl | StartPlannedVelOverride (The status is set to 0 when the planned velocity override triggers.)

This status is set to 0 when a stop function is called. The status remains 0 after the axis stops.

This status is also set to 0 when a jog or velocity command is started. These motion commands do not set this status to 1.

The following table lists the API functions that set this status to 0 before the function returns (as long as the API Wait Until Motion Start parameter is set to enabled).

Class | Function
Motion | StartJog , StartPosToJog , StartMovToJog , Stop , ExecQuickStop , ExecTimedStop
Velocity | StartVel , Stop , ExecQuickStop , StartPosToVel
Torque | StartPosToTrq , StartVelToTrq
AdvVelocity | SetConstantLinearVel , ResolveConstantLinearVel

This status is also set to 0 when one of the following conditions cause the axis to stop.

A limit switch is triggered for the axis with the DecServoOff , Dec , SlowDecServoOff , or SlowDec limit switch type. A following error alarm is triggered for the axis with the QuickStop following error alarm type. A velocity following
error alarm is triggered for the axis with the QuickStop velocity following error alarm type. A sync master axis has desynchronized with the DecServoOff or Dec master desync type. An emergency stop is triggered with the Level1 emergency
stop level.

This status is not updated for Sync axes.

## Axis Status

Part: 9/14

This status is also set to 1 in the abnormal case in which one of the motion commands in the above two tables are executed, but the target position is farther away than the Maximum Travel Distance .

Exec Superimposed Motion
Variable Name: | execSuperimposedMotion
Type: | bool
Update Timing: | Cyclic

TRUE: Axis is executing superimposed motion.

FALSE: Axis is not executing superimposed motion.

Cmd Acc
Variable Name: | cmdAcc
Type: | double
Unit: | user unit / second^2
Update Timing: | Cyclic

Instantaneous command acceleration calculated from command velocity (for Velocity mode axes) or command position (for Position mode axes).

This status is returned regardless of the motion command that is being executed.

Acc Flag
Variable Name: | accFlag
Type: | bool
Update Timing: | Acyclic

TRUE: Axis is accelerating.

FALSE: Axis is not accelerating.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

Class | Function | Remarks
Motion | StartPos , StartMov , StartCircularIntplPos , StartCircularIntplMov , StartHelicalIntplPos , StartHelicalIntplMov , StartJog , StartPosToJog , StartMovToJog , Stop , ExecQuickStop , ExecTimedStop , StopJogAtPos | -
StartLinearIntplPos , StartLinearIntplMov | This status is not supported (is set to 0) during the smoothing segment of a Smoothing type linear interpolation override.
Velocity | StartVel , Stop , ExecQuickStop , StartPosToVel | -
Torque | StartPosToTrq | Only during the position command.
StartVelToTrq | Only during the velocity command.
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation , StartCoordinatedPos | -
StartCSplinePos , StartCSplineMov , StartCBSplinePos , StartCBSplineMov | Only if the spline type is ProfileSplineCommand .
Sync | SetSyncMasterSlave , SetSyncCombine , SyncToJog , SetSyncGroup | This status is calculated for sync axes if the master axis is executing one of the functions in this table.

Dec Flag
Variable Name: | decFlag
Type: | bool
Update Timing: | Acyclic

TRUE: Axis is decelerating.

FALSE: Axis is not decelerating.

This status is supported for axes executing the following functions. For all other axes, this status will return 0.

Class | Function | Remarks
Motion | StartPos , StartMov , StartCircularIntplPos , StartCircularIntplMov , StartHelicalIntplPos , StartHelicalIntplMov , StartJog , StartPosToJog , StartMovToJog , Stop , ExecQuickStop , ExecTimedStop , StopJogAtPos | -
StartLinearIntplPos , StartLinearIntplMov | This status is not supported (is set to 0) during the smoothing segment of a Smoothing type linear interpolation override.
Velocity | StartVel , Stop , ExecQuickStop , StartPosToVel | -
Torque | StartPosToTrq | Only during the position command.
StartVelToTrq | Only during the velocity command.
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation , StartCoordinatedPos | -
StartCSplinePos , StartCSplineMov , StartCBSplinePos , StartCBSplineMov | Only if the spline type is ProfileSplineCommand .
Sync | SetSyncMasterSlave , SetSyncCombine , SyncToJog , SetSyncGroup | This status is calculated for sync axes if the master axis is executing one of the functions in this table. Also, sync axes with the Master Desync Type set to
DecServoOff or Dec that desynchronize with the master axis will set this status appropriately while decelerating.

In Pos
Variable Name: | inPos
Type: | bool
Update Timing: | Acyclic

TRUE: The axis is within the In Pos Width of the target position of the current motion command.

FALSE: The axis is not within the In Pos Width of the target position of the current motion command.

How the in position status is calculated during each operation state ( Op State ) is explained in the table below:

## Axis Status

Part: 10/14

OperationState | In Position Calculation
Idle | An axis that is idle will be in position if the absolute difference between the feedback position and the command position is within the in position width. If the axis is in the servo off state (the Servo On status is FALSE), the in
position status will return 0.
Pos | An axis that is executing the StartPos , StartMov , or StartCoordinatedPos position command will be in position if the absolute difference between the feedback position and the target position of the position command is within the in
position width. An axis that is executing the StartPosToJog , StartMovToJog , StartPosToVel , or StartPosToTrq position command will be in position if the absolute difference between the feedback position and the target position of the
position command is within the in position width, but the in position status returns 0 after the axis completes the position command. An axis that is executing a position command not listed above will calculate the in position status in the
same manner as an axis in Idle state.
Intpl | An axis that is executing a linear interpolation command ( StartLinearIntplPos or StartLinearIntplMov ) will be in position if the absolute difference between the command position and the target position of the interpolation for
that axis is within the in position width. The in position status returns 0 during the smoothing segment of a Smoothing type linear interpolation override. An axis that is executing a circular interpolation command ( StartCircularIntplPos ,
StartCircularIntplMov ), helical interpolation command ( StartHelicalIntplPos , StartHelicalIntplMov ), or path interpolation command ( StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov ) will be in position
if the distance from the current command position to the target position along the interpolation path is within the in position width (all interpolating axes will be in position at the same time). However, the Z axis of a helical
interpolation will be in position if the absolute difference between the command position and the target position of the interpolation for that axis is within the in position width. An axis that is executing a path interpolation with
rotation ( StartPathIntplWithRotation ) or a path interpolation with look ahead ( StartPathIntplLookahead ) will always return 0 for the in position status. An axis that is executing an interpolation command not listed above will calculate
the in position status in the same manner as an axis in Idle state.
Sync | A sync slave axis calculates the in position status in the same manner as its master axis, except the in position width parameter and feedback position are taken from the slave axis.
Stop | An axis that is executing any of the stop commands will return 0 for the in position status.
Jog | An axis that is executing a jog command will return 0 for the in position status.
Velocity | An axis that is executing a velocity command will return 0 for the in position status.
Home | An axis that is executing a homing operation will return 0 for the in position status.
GantryHome | An axis that is executing a gantry homing operation will return 0 for the in position status.
PVT | An axis that is executing a PVT command will return 0 for the in position status.
Other | An axis that is in an operation state other than the above operation states will calculate the in position status in the same manner as an axis in Idle state.

In Position State for Single Turn Axes

Single turn axes are set using the Single Turn Mode parameter.

Wraparound around the single turn encoder count range is considered when calculating the in position state for single turn axes. For example, if the single turn encoder count is the equivalent of 1000 user units, the in position width is
100 user units, and the cyclic command position is 0, the axis will be in position if the feedback position is between 900-1000 or between 0-100.

If a position command causes the axis to move a distance greater than one single turn encoder count, the axis will be in position each time the axis passes the target position inside the single turn encoder count range. For example, if the
single turn encoder count is the equivalent of 1000 user units, and a relative position command of 5000 user units is executed, the axis will wrap around the single turn range five times, passing by the target position four times and
stopping at the target position on the fifth lap. Each time the axis passes the target position, the axis will be in position as long as the distance between the feedback position and the target position is within the in position width.

Wraparound around the single turn encoder count range is NOT considered when calculating the in position state during the execution of an interpolation command.

In Pos 2
Variable Name: | inPos2
Type: | bool
Update Timing: | Acyclic

TRUE: The axis is within the In Pos Width 2 of the target position of the current motion command.

FALSE: The axis is not within the In Pos Width 2 of the target position of the current motion command.

This status is the same as the In Pos status except the In Pos Width 2 parameter is used instead of In Pos Width .

In Pos 3
Variable Name: | inPos3
Type: | bool
Update Timing: | Acyclic

TRUE: The axis is within the In Pos Width 3 of the target position of the current motion command.

FALSE: The axis is not within the In Pos Width 3 of the target position of the current motion command.

This status is the same as the In Pos status except the In Pos Width 3 parameter is used instead of In Pos Width .

In Pos 4
Variable Name: | inPos4
Type: | bool
Update Timing: | Acyclic

## Axis Status

Part: 11/14

TRUE: The axis is within the In Pos Width 4 of the target position of the current motion command.

FALSE: The axis is not within the In Pos Width 4 of the target position of the current motion command.

This status is the same as the In Pos status except the In Pos Width 4 parameter is used instead of In Pos Width .

In Pos 5
Variable Name: | inPos5
Type: | bool
Update Timing: | Acyclic

TRUE: The axis is within the In Pos Width 5 of the target position of the current motion command.

FALSE: The axis is not within the In Pos Width 5 of the target position of the current motion command.

This status is the same as the In Pos status except the In Pos Width 5 parameter is used instead of In Pos Width .

Cmd Distribution End
Variable Name: | cmdDistributionEnd
Type: | bool
Update Timing: | Acyclic

TRUE: The command position of the axis is equal to the target position of the current motion command. The actual position ( Actual Pos ) of the axis may still not be at the target position. This status indicates that the axis has completed
the motion command and is in Idle operation state.

FALSE: The command position of the axis is not equal to the target position of the current motion command. The axis is still executing the motion command.

This status is supported for axes executing the following functions.

Class | Function | Remarks
Motion | StartPos , StartMov , StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov , StartHelicalIntplPos , StartHelicalIntplMov , StartJog , StartPosToJog , StartMovToJog , Stop , ExecQuickStop ,
ExecTimedStop , StopJogAtPos | -
Velocity | StartVel , Stop , ExecQuickStop , StartPosToVel | -
Torque | StartPosToTrq , StartVelToTrq | -
Home | StartHome | -
AdvMotion | StartCSplinePos , StartCSplineMov , StartCBSplinePos , StartCBSplineMov , StartPVT , StartPT , StartVT , StartAT , StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation ,
StartPathIntplLookahead , StartCoordinatedPos | -
Sync | SetSyncMasterSlave , SetSyncCombine , SyncToJog , SetSyncGroup | This status is calculated for sync axes if the master axis is executing one of the functions in this table. Also, sync axes with the Master Desync Type set to
DecServoOff or Dec that desynchronize with the master axis will set this status appropriately while decelerating.
Other | Other | For axes executing a function that is not listed above, if the Op State of the axis is Idle and the Servo On state of the axis is TRUE, this status will be set to TRUE. Otherwise, this status will be set to FALSE. If the
motion of an axis is stopped, this status will be set to TRUE when the Op State of the axis becomes. Idle .

Pos Set
Variable Name: | posSet
Type: | bool
Update Timing: | Acyclic

TRUE: The command position of the axis is equal to the target position of the current motion command and the feedback position is within the Pos Set Width of the target position.

FALSE: The command position of the axis is not equal to the target position of the current motion command, or the feedback position is not within the Pos Set Width of the target position.

If the Cmd Distribution End status is TRUE, and the difference between the Actual Pos and Pos Cmd is less than or equal to the Pos Set Width parameter, this status will be set to TRUE. Otherwise, this status will be set to FALSE.

If the Servo On status is FALSE, this status will be set to FALSE.

Pos Set State for Single Turn Axes

Single turn axes are set using the Single Turn Mode parameter.

Wraparound around the single turn encoder count range is considered when calculating this status. For example, if the single turn encoder count is the equivalent of 1000 user units, the Pos Set Width is 100 user units, and the target
position is 0, this status will be set to TRUE if the feedback position is between 900-1000 or between 0-100.

Delayed Pos Set
Variable Name: | delayedPosSet
Type: | bool
Update Timing: | Acyclic

TRUE: The command position of the axis is equal to the target position of the current motion command and the feedback position remained within the Delayed Pos Set Width of the target position continuously for Delayed Pos Set Milliseconds
amount of time.

FALSE: The command position of the axis is not equal to the target position of the current motion command, or the feedback position is not within the Delayed Pos Set Width of the target position, or the axis did not remain within this range
continuously for Delayed Pos Set Milliseconds amount of time.

If the Servo On status is FALSE, this status will be set to FALSE.

Delayed Pos Set State for Single Turn Axes

Single turn axes are set using the Single Turn Mode parameter.

Wraparound around the single turn encoder count range is considered when calculating this status. For example, if the single turn encoder count is the equivalent of 1000 user units, the Delayed Pos Set Width is 100 user units, and the
target position is 0, this status will be set to TRUE if the feedback position is between 900-1000 or between 0-100 for Delayed Pos Set Milliseconds amount of time.

Cmd Distribution End Delayed Pos Set Diff
Variable Name: | cmdDistributionEndDelayedPosSetDiff
Type: | unsigned int
Unit: | communication cycles
Update Timing: | Acyclic

## Axis Status

Part: 12/14

The duration between when the Cmd Distribution End status was set and when the Delayed Pos Set status was set, in units of communication cycles. This value is set during the cycle that the Delayed Pos Set status is set. This value is
cleared whenever the Cmd Distribution End status changes from FALSE to TRUE.

Positive LS
Variable Name: | positiveLS
Type: | bool
Update Timing: | Cyclic

TRUE: Positive limit switch is on.

FALSE: Positive limit switch is off.

If the Invert Positive LS Polarity parameter is set to TRUE, this status will return TRUE when the positive limit switch signal from the servo is low and FALSE when the positive limit switch signal from the servo is high.

Negative LS
Variable Name: | negativeLS
Type: | bool
Update Timing: | Cyclic

TRUE: Negative limit switch is on.

FALSE: Negative limit switch is off.

If the Invert Negative LS Polarity parameter is set to TRUE, this status will return TRUE when the negative limit switch signal from the servo is low and FALSE when the negative limit switch signal from the servo is high.

Near Positive LS
Variable Name: | nearPositiveLS
Type: | bool
Update Timing: | Cyclic

TRUE: Positive near limit switch is on.

FALSE: Positive near limit switch is off.

If the Invert Near Positive LS Polarity parameter is set to TRUE, this status will return TRUE when the positive near limit switch signal is low and FALSE when the positive near limit switch signal is high.

This status will always return FALSE if the Near LS Type parameter is set to None or if the Near LS Type parameter is set to SeparatePositiveLSNegativeLS and the Near Positive LS Type parameter is set to None .

Near Negative LS
Variable Name: | nearNegativeLS
Type: | bool
Update Timing: | Cyclic

TRUE: Negative near limit switch is on.

FALSE: Negative near limit switch is off.

If the Invert Near Negative LS Polarity parameter is set to TRUE, this status will return TRUE when the negative near limit switch signal is low and FALSE when the negative near limit switch signal is high.

This status will always return FALSE if the Near LS Type parameter is set to None or if the Near LS Type parameter is set to SeparatePositiveLSNegativeLS and the Near Negative LS Type parameter is set to None .

External Positive LS
Variable Name: | externalPositiveLS
Type: | bool
Update Timing: | Cyclic

TRUE: Positive external limit switch is on.

FALSE: Positive external limit switch is off.

If the Invert External Positive LS Polarity parameter is set to TRUE, this status will return TRUE when the positive external limit switch signal is low and FALSE when the positive external limit switch signal is high.

This status will always return FALSE if the External LS Type parameter is set to None or if the External LS Type parameter is set to SeparatePositiveLSNegativeLS and the External Positive LS Type parameter is set to None .

External Negative LS
Variable Name: | externalNegativeLS
Type: | bool
Update Timing: | Cyclic

TRUE: Negative external limit switch is on.

FALSE: Negative external limit switch is off.

If the Invert External Negative LS Polarity parameter is set to TRUE, this status will return TRUE when the negative external limit switch signal is low and FALSE when the negative external limit switch signal is high.

This status will always return FALSE if the External LS Type parameter is set to None or if the External LS Type parameter is set to SeparatePositiveLSNegativeLS and the External Negative LS Type parameter is set to None .

Positive Soft Limit
Variable Name: | positiveSoftLimit
Type: | bool
Update Timing: | Cyclic

TRUE: Positive software limit is on.

FALSE: Positive software limit is off.

Negative Soft Limit
Variable Name: | negativeSoftLimit
Type: | bool
Update Timing: | Cyclic

TRUE: Negative software limit is on.

FALSE: Negative software limit is off.

Home State
Variable Name: | homeState
Type: | HomeState
Update Timing: | Cyclic

If the axis is executing a homing operation, this status contains the homing state of the axis.

Home Error
Variable Name: | homeError
Type: | HomeError
Update Timing: | Cyclic

The last encountered homing error code. This error code is cleared when an axis starts a new homing operation.

Home Offset
Variable Name: | homeOffset
Type: | double
Unit: | user unit
Update Timing: | Cyclic

The cumulative sum of the offsets applied from changes to the home position. This value will change after performing a homing operation.

Home Switch
Variable Name: | homeSwitch
Type: | bool
Update Timing: | Cyclic

TRUE: Home switch is on.

FALSE: Home switch is off.

If the Invert HS Polarity parameter is set to TRUE, this status will return TRUE when the home switch signal from the servo is low and FALSE when the home switch signal from the servo is high.

Home Done
Variable Name: | homeDone
Type: | bool
Update Timing: | Cyclic

TRUE: Homing is complete.

FALSE: Homing is not complete.

Homing can be executed using functions such as StartHome . This status can also be manually toggled using the SetHomeDone function.

If the Clear Home Done On Servo Off parameter is enabled for an axis, this status is set to FALSE when the servo is turned off. If the Clear Home Done On Comm Stop parameter is enabled for an axis, this status is set to FALSE when
communication is stopped. When the servo is offline (see Servo Offline ), this status is set to FALSE. This status is also set to FALSE when a new homing routine is started. When this status is set to FALSE, homing must be completed again
before this status becomes TRUE.

This status affects certain operations, such as the software limit (see Soft Limit Type ).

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
