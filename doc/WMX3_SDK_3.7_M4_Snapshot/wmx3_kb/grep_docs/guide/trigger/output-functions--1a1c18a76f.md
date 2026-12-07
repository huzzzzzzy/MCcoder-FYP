# Output Functions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Basic Motion > Trigger Motion > Trigger Events > Output Functions
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__t_r_g__e_v_e_n_t_s__o_u_t_p_u_t_f_u_n_c.html

## Output Functions

The available output functions are as follows.

Output Function | Description
TriggerMotion | When the input function evaluates to TRUE, the trigger motion will be executed.
SetReg | When the input function evaluates to TRUE, the specified register bit (0 to 7) is set to 1. When the input function evaluates to FALSE, the specified register bit is set to 0. Register bits can be used in the logic of another
trigger event. Parameters are specified with the SetReg struct.
