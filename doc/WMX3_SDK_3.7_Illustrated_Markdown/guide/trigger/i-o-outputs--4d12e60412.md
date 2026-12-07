# I/O Outputs

Reference edition: sdk37-r3
Target SDK: 3.7 project environment
Reference scope: project SDK 3.7


TOC: Motion Programming Guideline > Other Functions > Events > Outputs > I/O Outputs
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__e_v_t__o_u_t_p_u_t__i_o.html

## I/O Outputs

I/O type outputs are defined using the IOEventOutput class.

Input | Description
SetIOOutBit | Sets an I/O output bit. If the I/O output bit is changed by another function, this output function will not overwrite the I/O output bit until this event is triggered again (see Triggering Events ). This output function is
equivalent to calling the SetOutBit function.

## SDK 3.7 项目用法

- [io](../sdk37-compat/io.md)

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
