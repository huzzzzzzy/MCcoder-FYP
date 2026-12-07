# Minimum Velocity

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Basic Motion > Motion Profiles > Overview > Minimum Velocity
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__m_p_r__m_i_n_v_e_l.html

## Minimum Velocity

If the Enable Global Min Velocity parameter is set to TRUE, the Global Min Velocity parameter determines the minimum velocity that may be commanded during a motion profile. If the starting velocity or end velocity is smaller than the
minimum velocity, it will be increased to be at least equal to the minimum velocity.

The following plots show the position, velocity, and acceleration when the minimum velocity is less than the profile velocity.

The following plots show the position, velocity, and acceleration when the minimum velocity is greater than the profile velocity.
