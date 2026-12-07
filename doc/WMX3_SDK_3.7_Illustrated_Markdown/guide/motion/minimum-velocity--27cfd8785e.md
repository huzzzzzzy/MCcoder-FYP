# Minimum Velocity

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Overview > Minimum Velocity
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__m_i_n_v_e_l.html

## Minimum Velocity

If the Enable Global Min Velocity parameter is set to TRUE, the Global Min Velocity parameter determines the minimum velocity that may be commanded during a motion profile. If the starting velocity or end velocity is smaller than the
minimum velocity, it will be increased to be at least equal to the minimum velocity.

The following plots show the position, velocity, and acceleration when the minimum velocity is less than the profile velocity.

The following plots show the position, velocity, and acceleration when the minimum velocity is greater than the profile velocity.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_MPR\_image0.png](../../illustrations/WMXDOC_FUNC_MPR_image0.png)](../../illustrations/WMXDOC_FUNC_MPR_image0.png)

WMXDOC\_FUNC\_MPR\_image0.png

[![WMXDOC\_FUNC\_MPR\_image1.png](../../illustrations/WMXDOC_FUNC_MPR_image1.png)](../../illustrations/WMXDOC_FUNC_MPR_image1.png)

WMXDOC\_FUNC\_MPR\_image1.png
