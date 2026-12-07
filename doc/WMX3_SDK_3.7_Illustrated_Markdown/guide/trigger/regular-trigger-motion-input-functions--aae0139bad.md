# Regular Trigger Motion Input Functions

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Trigger Motion > Trigger Events > Input Functions > Regular Trigger Motion Input Functions
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__t_r_g__e_v_e_n_t_s__i_n_p_u_t_f_u_n_c__t_r_i_g_g_e_r_m_o_t_i_o_n.html

## Regular Trigger Motion Input Functions

These input functions are the same as the trigger conditions of regular trigger motion.

Input Function | Description
RemainingTime | Evaluates to TRUE when the remaining time of the motion executed by the trigger axis is equal to or less than the trigger value. Parameters are specified with the RemainingTime struct. See Remaining Time .
RemainingDistance | Evaluates to TRUE when the distance remaining for the motion executed by the trigger axis is equal to or less than the trigger value. Parameters are specified with the RemainingDistance struct. See Remaining Distance .
SameTimeCompletion | Evaluates to TRUE when the commanded motion would complete at the same time as the motion executed by the trigger axis. Parameters are specified with the SameTimeCompletion struct. See Same Time Completion .
CompletedTime | Evaluates to TRUE when the completed time of the motion executed by the trigger axis is equal to or greater than the trigger value. Parameters are specified with the CompletedTime struct. See Completed Time .
CompletedDistance | Evaluates to TRUE when the distance completed by the motion executed by the trigger axis is equal to or greater than the trigger value. Parameters are specified with the CompletedDistance struct. See Completed Distance .
StaggeredTimeCompletion | Evaluates to TRUE when the commanded motion would complete at an amount of time after the motion executed by the trigger axis completes. Parameters are specified with the StaggeredTimeCompletion struct. See
Staggered Time Completion .
StaggeredDistanceCompletion | Evaluates to TRUE when the commanded motion would have a particular distance remaining when the motion executed by the trigger axis completes. Only one StaggeredDistanceCompletion input function can be defined
for each trigger motion. Parameters are specified with the StaggeredDistanceCompletion struct. See Staggered Distance Completion .
DistanceToTarget | Evaluates to TRUE when the distance to the target position for the motion executed by the trigger axis is equal to or less than the trigger value. Parameters are specified with the DistanceToTarget struct. See Distance to
Target .
AxisIdle | Evaluates to TRUE when the trigger axis is in Idle operation state. Parameters are specified with the AxisIdle struct. See Other Trigger Types .

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image0.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image0.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image0.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image0.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image10.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image10.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image10.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image10.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image12.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image12.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image12.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image12.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image2.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image2.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image2.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image2.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image4.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image4.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image4.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image4.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image5.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image5.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image5.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image5.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image7.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image7.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image7.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image7.png

[![WMXDOC\_FUNC\_TRG\_TYPES\_image9.png](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image9.png)](../../illustrations/WMXDOC_FUNC_TRG_TYPES_image9.png)

WMXDOC\_FUNC\_TRG\_TYPES\_image9.png
