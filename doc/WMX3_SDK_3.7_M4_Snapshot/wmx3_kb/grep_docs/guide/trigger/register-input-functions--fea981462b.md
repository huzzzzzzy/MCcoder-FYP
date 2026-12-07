# Register Input Functions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Basic Motion > Trigger Motion > Trigger Events > Input Functions > Register Input Functions
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__t_r_g__e_v_e_n_t_s__i_n_p_u_t_f_u_n_c__r_e_g_i_s_t_e_r.html

## Register Input Functions

Register input functions evaluate logic using the values of registers as inputs. Each trigger motion has 8 registers numbered from 0 to 7 that are unique to that trigger motion. When a new trigger motion is started, all registers are set to
0. Registers can be set to 1 by defining trigger events with the SetReg output function.

Input Function | Description
Reg | Evaluates to TRUE when the specified register is 1 and FALSE otherwise. Parameters are specified with the Reg struct.
NotReg | Evaluates to TRUE when the specified register is 0 and FALSE otherwise. Parameters are specified with the NotReg struct.
OrReg | Evaluates to TRUE when either of the two specified registers is 1, and FALSE otherwise. Parameters are specified with the OrReg struct.
AndReg | Evaluates to TRUE when both of the two specified registers are 1, and FALSE otherwise. Parameters are specified with the AndReg struct.
XorReg | Evaluates to TRUE when only one of the two specified registers is 1, and FALSE otherwise. Parameters are specified with the XorReg struct.
NandReg | Evaluates to FALSE when both of the two specified registers are 1, and TRUE otherwise. Parameters are specified with the NandReg struct.
NorReg | Evaluates to FALSE when either of the two specified registers is 1, and TRUE otherwise. Parameters are specified with the NorReg struct.
XnorReg | Evaluates to FALSE when only one of the two specified registers is 1, and TRUE otherwise. Parameters are specified with the XnorReg struct.
