# Completed Time

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Trigger Motion > Completed Time
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__t_r_g__t_y_p_e_s__c_o_m_p__t_i_m_e.html

## Completed Time

The CompletedTime trigger motion will start the motion when the completed time of the motion executed by the trigger axis is equal to or greater than the trigger value. The trigger value is specified in units of milliseconds.

The following figure shows the timing that the trigger motion executes.

The trigger axis may be the same axis as the commanded axis.

The following figure shows the timing that the trigger motion executes if the trigger axis is the same as the commanded axis.

This trigger type is supported for trigger axes that are executing the following functions. If the trigger axis is not executing any of these functions, the trigger condition is immediately evaluated to TRUE.

Class | Function | Remarks
Motion | StartPos , StartMov | The trigger motion will not start while the trigger axis is paused with the Pause function (including when the axis is decelerating to a stop from the pause). When the Resume function is called, the completed
time will be reset to 0 and will be measured as the time from when the motion is resumed.
StartPosToJog | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the jog command before the trigger motion starts, the trigger
motion will start immediately.
StopJogAtPos | -
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, the trigger condition is evaluated using the completed time of the override interpolation and the
smoothing segment that connects the two interpolations. For Blending and FastBlending type linear interpolation and circular interpolation overrides, the trigger condition is evaluated using the completed time of both the override
interpolation and the original interpolation. The trigger motion will not start while the trigger axis is paused with the Pause function (including when the axis is decelerating to a stop from the pause). When the Resume function is called,
the completed time will be reset to 0 and will be measured as the time from when the motion is resumed.
StartHelicalIntplPos , StartHelicalIntplMov | The trigger motion will not start while the trigger axis is paused with the Pause function (including when the axis is decelerating to a stop from the pause). When the Resume function is called,
the completed time will be reset to 0 and will be measured as the time from when the motion is resumed.
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | After executing the Pause , OverridePathIntplVelocityMultiplier , and OverridePathIntpl3DVelocityMultiplier
functions, the trigger condition will not be satisfied until the motion of the trigger axis completes.
StartCoordinatedPos | Only the first axis executing the position command can be specified as the trigger axis.
Velocity | StartPosToVel | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the velocity command before the trigger motion
starts, the trigger motion will start immediately.
Torque | StartPosToTrq | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the torque command before the trigger motion starts,
the trigger motion will start immediately.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image10.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image10.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image10.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image10.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image11.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image11.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image11.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image11.png
