# Jerk-Limited

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Jerk-Limited
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__j_l.html

## Jerk-Limited

The Jerk-Limited profile is the fastest profile that can be generated with the specified limits for acceleration, deceleration, acceleration jerk, and deceleration jerk. Typically, the profile will appear to be partway between the
Trapezoidal and S-Curve profile types.

This profile uses the following profile parameters:

Parameter | Description
Velocity | Maximum velocity
Acc | Maximum acceleration
Dec | Maximum deceleration
Jerk Acc | Maximum acceleration jerk
Jerk Dec | Maximum deceleration jerk
Starting Velocity | Initial velocity
End Velocity | Final velocity

The following plots show the position, velocity, acceleration, and jerk of a jerk-limited profile.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_MPR\_JL\_image0.png](../../illustrations/WMXDOC_FUNC_MPR_JL_image0.png)](../../illustrations/WMXDOC_FUNC_MPR_JL_image0.png)

WMXDOC\_FUNC\_MPR\_JL\_image0.png
