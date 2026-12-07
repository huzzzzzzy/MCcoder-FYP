# Position Input Functions

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Trigger Motion > Trigger Events > Input Functions > Position Input Functions
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__t_r_g__e_v_e_n_t_s__i_n_p_u_t_f_u_n_c__p_o_s.html

## Position Input Functions

Position input functions evaluate whether the position of the axis is at certain values.

For these input functions, the axis command mode can be Position , Velocity , or Torque . In Velocity mode and Torque mode, the command position is set equal to the feedback position every cycle, so the feedback position is used to evaluate
the condition regardless of the value of the useFeedback option.

Input Function | Description
EqualPos | Evaluates to TRUE when the position of the specified axis equals the specified value, and FALSE otherwise. The condition evaluates to TRUE when one of the following is true. The axis position is between [trigger position +
tolerance] and [trigger position - tolerance] . The axis position can be equal to [trigger position + tolerance] or [trigger position - tolerance] . The axis position from the last cycle is between [trigger position + tolerance] and
[trigger position - tolerance] . The axis position from the last cycle can be equal to [trigger position + tolerance] or [trigger position - tolerance] . The axis position is greater than [trigger position + tolerance] and the axis position
from the last cycle is less than [trigger position - tolerance] . This indicates that the axis moved past the trigger position between this cycle and the last cycle. The axis position is less than [trigger position - tolerance] and the axis
position from the last cycle is greater than [trigger position + tolerance] . This indicates that the axis moved past the trigger position between this cycle and the last cycle. The tolerance is 0.5 user units by default, but can be changed
by setting the enableTolerance option to 1 and setting the tolerance parameter to the desired value. The following figure shows the movement of the axis position over several cycles. In the cycles for which the condition evaluates to TRUE,
the position is shown as a red dot, and in the cycles for which the condition evaluates to FALSE, the position is shown as a black dot. Wraparound is considered for Single Turn axes. For example, if the trigger position is 0 and the axis
wraps around from position 1 to position Single Turn Encoder Count over one cycle, the condition will still evaluate to TRUE. Parameters are specified with the EqualPos struct.
GreaterPos | Evaluates to TRUE when the position of the specified axis is greater than the specified value, and FALSE otherwise. The condition evaluates to TRUE when one of the following is true. The axis position is greater than the
trigger position. The condition will not evaluate to TRUE if the axis position is equal to the trigger position. The following figure shows the movement of the axis position over several cycles. In the cycles for which the condition
evaluates to TRUE, the position is shown as a red dot, and in the cycles for which the condition evaluates to FALSE, the position is shown as a black dot. Parameters are specified with the GreaterPos struct.
LessPos | Evaluates to TRUE when the position of the specified axis is less than the specified value, and FALSE otherwise. The condition evaluates to TRUE when one of the following is true. The axis position is less than the trigger
position. The condition will not evaluate to TRUE if the axis position is equal to the trigger position. The following figure shows the movement of the axis position over several cycles. In the cycles for which the condition evaluates to
TRUE, the position is shown as a red dot, and in the cycles for which the condition evaluates to FALSE, the position is shown as a black dot. Parameters are specified with the LessPos struct.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image11.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image11.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image11.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image11.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image14.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image14.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image14.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image14.png

[![WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image8.png](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image8.png)](../../illustrations/WMXDOC_FUNC_TRG_EVENTS_INPUTFUNC_image8.png)

WMXDOC\_FUNC\_TRG\_EVENTS\_INPUTFUNC\_image8.png
