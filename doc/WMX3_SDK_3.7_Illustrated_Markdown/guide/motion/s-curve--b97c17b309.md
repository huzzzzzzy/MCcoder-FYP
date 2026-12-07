# S-Curve

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > S-Curve
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__s_c_v.html

## S-Curve

In the S-Curve profile, the acceleration curve of the profile is divided into two equal parts. In the first half, the acceleration increases at a constant rate. In the second half, the acceleration decreases at a constant rate. This
generates a smooth "S" shaped acceleration curve. The deceleration curve is generated similarly.

Compared to the Trapezoidal profile, if the acceleration time is kept the same, the maximum acceleration will be twice as large.

This profile uses the following profile parameters:

Parameter | Description
Velocity | Maximum velocity
Acc | Average acceleration
Dec | Average deceleration
Starting Velocity | Initial velocity
End Velocity | Final velocity

The following plots show the position, velocity, acceleration, and jerk of a S-curve profile.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_MPR\_SCV\_image0.png](../../illustrations/WMXDOC_FUNC_MPR_SCV_image0.png)](../../illustrations/WMXDOC_FUNC_MPR_SCV_image0.png)

WMXDOC\_FUNC\_MPR\_SCV\_image0.png
