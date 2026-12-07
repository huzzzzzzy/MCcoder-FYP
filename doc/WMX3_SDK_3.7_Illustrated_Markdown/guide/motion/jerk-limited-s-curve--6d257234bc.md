# Jerk-Limited S-Curve

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Jerk-Limited S-Curve
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__j_l_s_c_v.html

## Jerk-Limited S-Curve

In the Jerk-Limited S-Curve profile, the acceleration curve of the profile is divided into two equal parts. In each half, the acceleration increases or decreases at a constant rate such that the specified acceleration and acceleration jerk
limits are not exceeded. The deceleration curve is also generated similarly with the specified deceleration and deceleration jerk limits.

The differences between this profile and the S-Curve profile are that the acceleration jerk and deceleration jerk are specified, and that the acceleration and deceleration are specified as a limit instead of an average value.

This profile uses the following profile parameters:

Parameter | Description
Velocity | Maximum velocity
Acc | Maximum acceleration
Dec | Maximum deceleration
Jerk Acc | Maximum acceleration jerk
Jerk Dec | Maximum deceleration jerk
Starting Velocity | Initial velocity
End Velocity | Final velocity

The following plots show the position, velocity, acceleration, and jerk of a jerk-limited S-curve profile.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_MPR\_JLSCV\_image0.png](../../illustrations/WMXDOC_FUNC_MPR_JLSCV_image0.png)](../../illustrations/WMXDOC_FUNC_MPR_JLSCV_image0.png)

WMXDOC\_FUNC\_MPR\_JLSCV\_image0.png
