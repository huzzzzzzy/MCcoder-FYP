# Staggered Distance Completion

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Trigger Motion > Staggered Distance Completion
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__t_r_g__t_y_p_e_s__s_t_a_g__d_i_s_t__c_o_m_p.html

## Staggered Distance Completion

The StaggeredDistanceCompletion trigger type will start the motion at a timing that causes it to have a particular distance remaining when the motion executed by the trigger axis completes. This distance is specified by the trigger value in
user units.

If no such timing exists, the trigger motion will start immediately and will have a greater distance remaining than the trigger value when the motion executed by the trigger axis completes.

This trigger type will not trigger until the commanded axis is in the Idle state.

The trigger axis should not be the same axis as the commanded axis. If the specified trigger axis is the same as a commanded axis, the trigger motion will start when the axis finishes the current motion.

The trigger value must not be negative. If the trigger value is negative, the trigger motion will start when the trigger axis finishes its motion.

The following figure shows the timing that the trigger motion executes.

This trigger type is supported for trigger axes that are executing the following functions. If the trigger axis is not executing any of these functions, the trigger condition is immediately evaluated to TRUE.

Class | Function | Remarks
Motion | StartPos , StartMov | The trigger motion will not start while the trigger axis is paused with the Pause function (including when the axis is decelerating to a stop from the pause).
StartPosToJog | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the jog command before the trigger motion starts, the trigger
motion will start immediately.
StopJogAtPos | -
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, the trigger condition is evaluated using the distance moved during the override interpolation,
but not the smoothing segment that connects the two interpolations. For Blending and FastBlending type linear interpolation and circular interpolation overrides, the trigger condition is evaluated using the completed distance of the
override interpolation. The trigger motion will not start while the trigger axis is paused with the Pause function (including when the axis is decelerating to a stop from the pause).
StartHelicalIntplPos , StartHelicalIntplMov | The trigger motion will not start while the trigger axis is paused with the Pause function (including when the axis is decelerating to a stop from the pause).
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | -
StartCoordinatedPos | Only the first axis executing the position command can be specified as the trigger axis.
Velocity | StartPosToVel | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the velocity command before the trigger motion
starts, the trigger motion will start immediately.
Torque | StartPosToTrq | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the torque command before the trigger motion starts,
the trigger motion will start immediately.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image9.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image9.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image9.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image9.png
