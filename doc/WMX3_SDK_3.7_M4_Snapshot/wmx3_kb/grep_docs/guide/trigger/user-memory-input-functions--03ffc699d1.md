# User Memory Input Functions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Basic Motion > Trigger Motion > Trigger Events > Input Functions > User Memory Input Functions
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__t_r_g__e_v_e_n_t_s__i_n_p_u_t_f_u_n_c__u_s_e_r_m_e_m_o_r_y.html

## User Memory Input Functions

User memory input functions evaluate logic using the values of User Memory as inputs.

Input Function | Description
MBit | Evaluates to TRUE when the specified user memory bit is 1 and FALSE otherwise. Parameters are specified with the MBit struct.
NotMBit | Evaluates to TRUE when the specified user memory bit is 0 and FALSE otherwise. Parameters are specified with the NotMBit struct.
OrMBit | Evaluates to TRUE when either of the two specified user memory bits is 1, and FALSE otherwise. Parameters are specified with the OrMBit struct.
AndMBit | Evaluates to TRUE when both of the two specified user memory bits are 1, and FALSE otherwise. Parameters are specified with the AndMBit struct.
XorMBit | Evaluates to TRUE when only one of the two specified user memory bits is 1, and FALSE otherwise. Parameters are specified with the XorMBit struct.
NandMBit | Evaluates to FALSE when both of the two specified user memory bits are 1, and TRUE otherwise. Parameters are specified with the NandMBit struct.
NorMBit | Evaluates to FALSE when either of the two specified user memory bits is 1, and TRUE otherwise. Parameters are specified with the NorMBit struct.
XnorMBit | Evaluates to FALSE when only one of the two specified user memory bits is 1, and TRUE otherwise. Parameters are specified with the XnorMBit struct.
