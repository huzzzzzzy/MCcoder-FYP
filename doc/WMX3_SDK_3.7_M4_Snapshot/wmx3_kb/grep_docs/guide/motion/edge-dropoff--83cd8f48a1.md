# Edge Dropoff

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Other Functions > Compensation > Two-Dimensional (2D) Pitch Error Compensation > Edge Dropoff
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p_2_d_p_e__e_d_g_e__d_r_o_p_o_f_f.html

## Edge Dropoff

The Edge Dropoff Distance specifies the distance beyond the area where pitch points are defined over which the offset reduces to 0. This distance is defined separately for each reference axis.

An example of the offsets when the Edge Dropoff Distance is set to 2000 for both reference axes is shown below. The area where pitch points are defined is 0 to 2000 for both reference axes.

If the Edge Dropoff Distance is set to 0, the offsets will not reduce to 0 at the edges.

An example of the offsets when the Edge Dropoff Distance is set to 0 for both reference axes is shown below. The same pitch points as the above example are used.
