# Time Acceleration Jerk Ratio

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Time Acceleration Jerk Ratio
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__t_a_j_r_t.html

## Time Acceleration Jerk Ratio

The Time Acceleration Jerk Ratio profile is identical to the Jerk Ratio profile, except the acceleration and deceleration are specified in units of time instead of user units per second^2.

This profile uses the following profile parameters:

Parameter | Description
Velocity | Maximum velocity
Acceleration Time | Acceleration time in milliseconds
Deceleration Time | Deceleration time in milliseconds
Jerk Acc Ratio | Acceleration jerk ratio
Jerk Dec Ratio | Deceleration jerk ratio
Starting Velocity | Initial velocity
End Velocity | Final velocity

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
