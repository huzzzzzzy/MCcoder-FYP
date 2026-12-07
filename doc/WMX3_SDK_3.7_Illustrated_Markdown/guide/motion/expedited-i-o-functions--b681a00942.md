# Expedited I/O Functions

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > I/O > Expedited I/O Functions
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__i_o__e_x_p_e_d_i_t_e_d.html

## Expedited I/O Functions

I/O functions containing the "Ex" suffix are expedited I/O functions. Expedited I/O functions directly access the memory containing the input address space or the output address space, bypassing the normal API execution processing. This
improves the performance, which may be important when many I/O functions are called in a short period of time, or when the response of the I/O function must be as fast as possible.

Because the normal API execution processing is bypassed, expedited I/O functions cannot be executed from the API Buffer . For more information, see API Functions with Special Properties .

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
