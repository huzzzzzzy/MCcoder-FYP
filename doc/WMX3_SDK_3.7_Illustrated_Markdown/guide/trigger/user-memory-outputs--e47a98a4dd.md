# User Memory Outputs

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Events > Outputs > User Memory Outputs
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__e_v_t__o_u_t_p_u_t__u_s_e_r_m_e_m_o_r_y.html

## User Memory Outputs

User Memory type outputs are defined using the UserMemoryEventOutput class.

Input | Description
SetMBit | Sets a user memory output bit. If the user memory bit is changed by another function, this output function will not overwrite the user memory bit until this event is triggered again (see Triggering Events ). This output function
is equivalent to calling the SetMBit function.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
