# Distance to Target

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Trigger Motion > Distance to Target
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__t_r_g__t_y_p_e_s__d_i_s_t__t_o__t_a_r_g_e_t.html

## Distance to Target

The DistanceToTarget trigger type will start the motion when the distance to the target position for the motion executed by the trigger axis is equal to or less than the trigger value. The trigger value is specified in user units.

This trigger type is similar to the RemainingDistance trigger type, except it calculates the distance as the linear distance to the target position and not the distance along the interpolation path.

For linear interpolation, the two distances are identical. For circular interpolation or path interpolation, the distances may be different, as illustrated in the following figure.

The trigger axis may be the same axis as the commanded axis.

This trigger type is supported for trigger axes that are executing the following functions. If the trigger axis is not executing any of these functions, the trigger condition is immediately evaluated to TRUE.

Class | Function | Remarks
Motion | StartPos , StartMov | The trigger motion will not start while the trigger axis is paused with the Pause function (including when the axis is decelerating to a stop from the pause).
StartPosToJog | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the jog command before the trigger motion starts, the trigger
motion will start immediately.
StopJogAtPos | -
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov , StartHelicalIntplPos , StartHelicalIntplMov | The trigger motion will not start while the trigger axis is paused with the Pause function (including
when the axis is decelerating to a stop from the pause).
Velocity | StartPosToVel | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the velocity command before the trigger motion
starts, the trigger motion will start immediately.
Torque | StartPosToTrq | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the torque command before the trigger motion starts,
the trigger motion will start immediately.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image12.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image12.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image12.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image12.png
