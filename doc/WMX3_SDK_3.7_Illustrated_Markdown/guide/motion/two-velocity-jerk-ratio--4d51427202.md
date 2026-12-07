# Two Velocity Jerk Ratio

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Two Velocity Jerk Ratio
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__t_v_j_r_t.html

## Two Velocity Jerk Ratio

In the Two-Velocity Jerk Ratio profile, the shape of the acceleration curve is determined by the acceleration jerk ratio, which is defined as the ratio of the time where the acceleration is changing (jerk is nonzero) to the total
acceleration time. After the axis accelerates to the profile velocity, the axis accelerates at a constant intermediate acceleration rate until it reaches the second velocity. After reaching the second velocity, the axis decelerates using
the deceleration jerk ratio. The acceleration jerk ratio and deceleration jerk ratio must be values between 0 and 1 inclusive.

The intermediate acceleration used to accelerate from the first velocity to the second velocity is calculated automatically. The intermediate acceleration can never exceed the specified profile acceleration. If the target position is too
close to reach the second velocity with the given acceleration and deceleration, the axis will start decelerating before reaching the second velocity.

The first velocity must be smaller than the second velocity. If the first velocity is greater than the second velocity, it will be set equal to the second velocity.

Two-velocity profiles are incompatible with jog or velocity commands.

This profile uses the following profile parameters:

Parameter | Description
Velocity | First target velocity
Acc | Average acceleration
Dec | Average deceleration
Jerk Acc Ratio | Acceleration jerk ratio
Jerk Dec Ratio | Deceleration jerk ratio
Starting Velocity | Initial velocity
End Velocity | Final velocity
Second Velocity | Second target velocity

The following plots show the position, velocity, acceleration, and jerk of a two-velocity jerk ratio profile with a jerk ratio of 0.5.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_MPR\_TVJRT\_image0.png](../../illustrations/WMXDOC_FUNC_MPR_TVJRT_image0.png)](../../illustrations/WMXDOC_FUNC_MPR_TVJRT_image0.png)

WMXDOC\_FUNC\_MPR\_TVJRT\_image0.png
