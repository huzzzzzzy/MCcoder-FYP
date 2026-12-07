# Advanced-S

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Advanced-S
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__a_d_v.html

## Advanced-S

In the Advanced-S profile, the acceleration jerk and deceleration jerk will change linearly. The acceleration and acceleration jerk are both 0 at the beginning of the profile, and are continuous throughout the profile. In addition, the
acceleration jerk ratio (and deceleration jerk ratio) may be specified to determine the ratio of the time where the acceleration is changing (jerk is nonzero) to the total acceleration time. The acceleration jerk ratio and deceleration jerk
ratio must be values between 0 and 1 inclusive. A higher jerk ratio will result in a higher maximum acceleration and lower maximum jerk.

If the acceleration jerk ratio and deceleration jerk ratio are both 0, the profile becomes identical to the Trapezoidal profile.

This profile uses the following profile parameters:

Parameter | Description
Velocity | Maximum velocity
Acc | Average acceleration
Dec | Average deceleration
Jerk Acc Ratio | Acceleration jerk ratio
Jerk Dec Ratio | Deceleration jerk ratio
Starting Velocity | Initial velocity
End Velocity | Final velocity

The following plots show the position, velocity, acceleration, and jerk of an advanced-S profile with a jerk ratio of 0 (identical to the Trapezoidal profile).

The following plots show the position, velocity, acceleration, and jerk of an advanced-S profile with a jerk ratio of 1.

The following plots show the position, velocity, acceleration, and jerk of an advanced-S profile with a jerk ratio of 0.5.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_MPR\_ADV\_image0.png](../../illustrations/WMXDOC_FUNC_MPR_ADV_image0.png)](../../illustrations/WMXDOC_FUNC_MPR_ADV_image0.png)

WMXDOC\_FUNC\_MPR\_ADV\_image0.png

[![WMXDOC\_FUNC\_MPR\_ADV\_image1.png](../../illustrations/WMXDOC_FUNC_MPR_ADV_image1.png)](../../illustrations/WMXDOC_FUNC_MPR_ADV_image1.png)

WMXDOC\_FUNC\_MPR\_ADV\_image1.png

[![WMXDOC\_FUNC\_MPR\_ADV\_image2.png](../../illustrations/WMXDOC_FUNC_MPR_ADV_image2.png)](../../illustrations/WMXDOC_FUNC_MPR_ADV_image2.png)

WMXDOC\_FUNC\_MPR\_ADV\_image2.png
