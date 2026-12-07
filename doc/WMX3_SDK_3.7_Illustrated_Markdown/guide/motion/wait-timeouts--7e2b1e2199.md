# Wait Timeouts

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Wait Operation > Wait Timeouts
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__w_a_i_t__i_n_t_e_r_p_o_l_a_t_i_o_n__t_i_m_e_o_u_t.html

## Wait Timeouts

Several Wait functions have a wait time parameter. This parameter can be set to specify a maximum wait time. If this time elapses before the wait condition is satisfied, the Wait function will return a WaitTimeout error.

This parameter is used to handle errors in which the Wait function takes an unexpectedly long time to return or never returns.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
