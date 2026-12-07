# Two Velocity Trapezoidal

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Two Velocity Trapezoidal
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__t_v_t_p_z.html

## Two Velocity Trapezoidal

In the Two-Velocity Trapezoidal profile, the axis accelerates at the specified constant rate until the profile velocity is reached. After reaching the profile velocity, the axis accelerates at a constant intermediate acceleration rate until
it reaches the second velocity. After reaching the second velocity, the axis decelerates at the specified constant rate to stop at the target position.

The intermediate acceleration used to accelerate from the first velocity to the second velocity is calculated automatically. The intermediate acceleration can never exceed the specified profile acceleration. If the target position is too
close to reach the second velocity with the given acceleration and deceleration, the axis will start decelerating before reaching the second velocity.

The first velocity must be smaller than the second velocity. If the first velocity is greater than the second velocity, it will be set equal to the second velocity.

Two-velocity profiles are incompatible with jog or velocity commands.

This profile uses the following profile parameters:

Parameter | Description
Velocity | First target velocity
Acc | Maximum acceleration
Dec | Maximum deceleration
Starting Velocity | Initial velocity
End Velocity | Final velocity
Second Velocity | Second target velocity

The following plots show the position, velocity, acceleration, and jerk of a two-velocity trapezoidal profile.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_MPR\_TVTPZ\_image0.png](../../illustrations/WMXDOC_FUNC_MPR_TVTPZ_image0.png)](../../illustrations/WMXDOC_FUNC_MPR_TVTPZ_image0.png)

WMXDOC\_FUNC\_MPR\_TVTPZ\_image0.png
