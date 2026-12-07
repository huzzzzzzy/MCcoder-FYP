# Overtravel

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Override Motion > Overtravel
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__o_v_r_d__o_v_e_r_t_r_a_v_e_l.html

## Overtravel

When a motion command is executed as an override, the velocity of the axis may be high enough that the axis cannot stop at the target position even if it immediately starts to decelerate.

The Prohibit Overtravel parameter determines the profile shape in this case. This parameter is set to ChangeDeceleration by default.

## Disabled Type

If the prohibit overtravel parameter is set to Disabled , the axis will immediately start to decelerate but be unable to stop at the target position. After the axis stops, the axis will reverse direction and move back to the target
position.

The following plots show the position, velocity, and acceleration when the prohibit overtravel parameter is set to Disabled .

## Disabled Type > ChangeDeceleration Type

If the prohibit overtravel parameter is set to ChangeDeceleration , the profile deceleration is increased and the axis starts to decelerate immediately to stop at the target position.

The following plots show the position, velocity, and acceleration when the prohibit overtravel parameter is set to ChangeDeceleration .

## Disabled Type > ChangeInitialVelocity Type

If the prohibit overtravel parameter is set to ChangeInitialVelocity , the current velocity of the axis is decreased enough so that the axis can start to decelerate immediately at the profile parameter and stop at the target position.

The following plots show the position, velocity, and acceleration when the prohibit overtravel parameter is set to ChangeInitialVelocity .

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_OVRD\_image4.png](../../illustrations/WMXDOC_FUNC_OVRD_image4.png)](../../illustrations/WMXDOC_FUNC_OVRD_image4.png)

WMXDOC\_FUNC\_OVRD\_image4.png

[![WMXDOC\_FUNC\_OVRD\_image5.png](../../illustrations/WMXDOC_FUNC_OVRD_image5.png)](../../illustrations/WMXDOC_FUNC_OVRD_image5.png)

WMXDOC\_FUNC\_OVRD\_image5.png

[![WMXDOC\_FUNC\_OVRD\_image6.png](../../illustrations/WMXDOC_FUNC_OVRD_image6.png)](../../illustrations/WMXDOC_FUNC_OVRD_image6.png)

WMXDOC\_FUNC\_OVRD\_image6.png
