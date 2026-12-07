# I/O Input Functions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Basic Motion > Trigger Motion > Trigger Events > Input Functions > I/O Input Functions
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__t_r_g__e_v_e_n_t_s__i_n_p_u_t_f_u_n_c__i_o.html

## I/O Input Functions

I/O input functions evaluate logic using the values of I/O as inputs.

Input Function | Description
IOBit | Evaluates to TRUE when the specified I/O input or output bit is 1 and FALSE otherwise. Parameters are specified with the IOBit struct.
NotIOBit | Evaluates to TRUE when the specified I/O input or output bit is 0 and FALSE otherwise. Parameters are specified with the NotIOBit struct.
OrIOBit | Evaluates to TRUE when either of the two specified I/O input or output bits is 1, and FALSE otherwise. Parameters are specified with the OrIOBit struct.
AndIOBit | Evaluates to TRUE when both of the two specified I/O input or output bits are 1, and FALSE otherwise. Parameters are specified with the AndIOBit struct.
XorIOBit | Evaluates to TRUE when only one of the two specified I/O input or output bits is 1, and FALSE otherwise. Parameters are specified with the XorIOBit struct.
NandIOBit | Evaluates to FALSE when both of the two specified I/O input or output bits are 1, and TRUE otherwise. Parameters are specified with the NandIOBit struct.
NorIOBit | Evaluates to FALSE when either of the two specified I/O input or output bits is 1, and TRUE otherwise. Parameters are specified with the NorIOBit struct.
XnorIOBit | Evaluates to FALSE when only one of the two specified I/O input or output bits is 1, and TRUE otherwise. Parameters are specified with the XnorIOBit struct.
