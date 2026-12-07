# Override to Lower Velocity

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Override Motion > Override to Lower Velocity
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__o_v_r_d__v_e_l.html

## Override to Lower Velocity

If the profile velocity of the override command is less than the current velocity of the axis, the axis will decelerate to the velocity of the override command.

The deceleration parameter of the motion profile ( dec ) is used to decelerate to the profile velocity, and not the acceleration parameter ( acc ).

The following plots show the position, velocity, and acceleration of an override motion command with a smaller profile velocity.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_OVRD\_image1.png](../../illustrations/WMXDOC_FUNC_OVRD_image1.png)](../../illustrations/WMXDOC_FUNC_OVRD_image1.png)

WMXDOC\_FUNC\_OVRD\_image1.png
