# Completed Distance

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Trigger Motion > Completed Distance
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__t_r_g__t_y_p_e_s__c_o_m_p__d_i_s_t.html

## Completed Distance

The CompletedDistance trigger type will start the motion when the distance completed by the motion executed by the trigger axis is equal to or greater than the trigger value. The distance completed is the distance the axis has moved after
starting the motion command. The trigger value is specified in user units.

The following figure shows the timing that the trigger motion executes.

The trigger axis may be the same axis as the commanded axis.

The following figure shows the timing that the trigger motion executes if the trigger axis is the same as the commanded axis.

Interpolation Motions: A virtual axis functions as the trigger axis, defined by the tangential (path) coordinate system. The distance concept differs: Euclidean for linear interpolation and arc length for circular interpolation.

The following figure shows the different meaning of completed distance between linear interpolation and circular interpolation.

This trigger type is supported for trigger axes that are executing the following functions. If the trigger axis is not executing any of these functions, the trigger condition is immediately evaluated to TRUE.

Class | Function | Remarks
Motion | StartPos , StartMov | The trigger motion will not start while the trigger axis is paused with the Pause function (including when the axis is decelerating to a stop from the pause). When the Resume function is called, the completed
distance of the motion will be reset to 0 and will be measured as the distance from when the motion is resumed.
StartPosToJog | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the jog command before the trigger motion starts, the trigger
motion will start immediately.
StopJogAtPos | -
StartLinearIntplPos , StartLinearIntplMov , StartCircularIntplPos , StartCircularIntplMov | For Smoothing type linear interpolation overrides, the trigger condition is evaluated using the distance moved during the override interpolation,
but not the smoothing segment that connects the two interpolations. For Blending and FastBlending type linear interpolation and circular interpolation overrides, the trigger condition is evaluated using the completed distance of the
override interpolation. The trigger motion will not start while the trigger axis is paused with the Pause function (including when the axis is decelerating to a stop from the pause). When the Resume function is called, the completed
distance of the motion will be reset to 0 and will be measured as the distance from when the motion is resumed.
StartHelicalIntplPos , StartHelicalIntplMov | The trigger motion will not start while the trigger axis is paused with the Pause function (including when the axis is decelerating to a stop from the pause). When the Resume function is called,
the completed distance of the motion will be reset to 0 and will be measured as the distance from when the motion is resumed.
AdvMotion | StartPathIntplPos , StartPathIntplMov , StartPathIntpl3DPos , StartPathIntpl3DMov , StartPathIntplWithRotation | -
StartCoordinatedPos | Only the first axis executing the position command can be specified as the trigger axis.
Velocity | StartPosToVel | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the velocity command before the trigger motion
starts, the trigger motion will start immediately.
Torque | StartPosToTrq | The trigger motion will start when the trigger condition is satisfied while the trigger axis is executing the position command. If the trigger axis transitions to the torque command before the trigger motion starts,
the trigger motion will start immediately.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image14.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image14.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image14.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image14.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image5.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image5.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image5.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image5.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image6.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image6.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image6.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image6.png
