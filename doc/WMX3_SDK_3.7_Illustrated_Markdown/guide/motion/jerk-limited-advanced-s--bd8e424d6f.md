# Jerk-Limited Advanced-S

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Jerk-Limited Advanced-S
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__j_l_a_d_v.html

## Jerk-Limited Advanced-S

In the Jerk-Limited Advanced-S profile, the acceleration jerk and deceleration jerk will change linearly. The acceleration and acceleration jerk are both 0 at the beginning of the profile, and are continuous throughout the profile. In
addition, the acceleration and acceleration jerk will remain within the specified acceleration and acceleration jerk limits while accelerating and the specified deceleration and deceleration jerk limits while decelerating.

This profile uses the following profile parameters:

Parameter | Description
Velocity | Maximum velocity
Acc | Maximum acceleration
Dec | Maximum deceleration
Jerk Acc | Maximum acceleration jerk
Jerk Dec | Maximum deceleration jerk
Starting Velocity | Initial velocity
End Velocity | Final velocity

The following plots show the position, velocity, acceleration, and jerk of a jerk-limited advanced-S profile.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_MPR\_JLADV\_image0.png](../../illustrations/WMXDOC_FUNC_MPR_JLADV_image0.png)](../../illustrations/WMXDOC_FUNC_MPR_JLADV_image0.png)

WMXDOC\_FUNC\_MPR\_JLADV\_image0.png
