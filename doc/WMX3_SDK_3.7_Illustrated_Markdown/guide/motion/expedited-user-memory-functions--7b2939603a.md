# Expedited User Memory Functions

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > User Memory > Expedited User Memory Functions
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__u_s_e_r__m_e_m_o_r_y__e_x_p_e_d_i_t_e_d.html

## Expedited User Memory Functions

User memory functions containing the "Ex" suffix are expedited user memory functions. Expedited user memory functions directly access the memory containing the user memory address space, bypassing the normal API execution processing. This
improves the performance, which may be important when many user memory functions are called in a short period of time, or when the response of the user memory function must be as fast as possible.

Because the normal API execution processing is bypassed, expedited user memory functions cannot be executed from the API Buffer . For more information, see API Functions with Special Properties .

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
