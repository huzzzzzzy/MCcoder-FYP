# Error Codes

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: EtherCAT Platform > Error Codes
Scope: programming
Source: _w_m_x3__p_l_a_t_f_o_r_m__f_u_n_c__e_c__e_r_r_c_o_d_e.html

## Error Codes

Every function in the Ec API returns ErrorCode::None on success or another error code on failure. The error code explains what caused the function to fail.

The ErrorToString function will return the string representation of an library error code returned by one of the functions in Ec API .

In addition, the EtherCAT platform can signal module failures by error codes on the console screen.

The following sections contain information of the library error codes and error codes on the console screen.

Library error codes Error codes on the console screen

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
