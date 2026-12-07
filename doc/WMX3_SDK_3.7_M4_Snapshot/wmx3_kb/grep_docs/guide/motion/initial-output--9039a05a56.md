# Initial Output

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Other Functions > I/O > Initial Output
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__i_o__i_n_i_t_i_a_l__o_u_t_p_u_t.html

## Initial Output

The initial output is the initial value that is contained in the output address space when communication is started.

Initial outputs can be individually enabled or disabled for each byte of the output address space. When communication is started, the initial output is copied to each byte in the output address space for which the initial output is enabled.
All other values in the output address space are unchanged.

The following figure shows how the values contained in the output address space are changed by the initial output when communication is started.

By default, the initial output is disabled for all bytes in the output address space.

The following functions are used to enable or disable the initial output and set the initial output value.

SetInitialOutByte SetInitialOutBytes

The following functions can be used to get the current initial output configuration.

GetInitialOutByte GetInitialOutBytes GetInitialOutByteInterruptId GetInitialOutBytesInterruptId
