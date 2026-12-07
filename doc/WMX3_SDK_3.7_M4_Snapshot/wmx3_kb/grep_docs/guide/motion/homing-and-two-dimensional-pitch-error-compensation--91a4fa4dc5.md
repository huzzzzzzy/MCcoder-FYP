# Homing and Two-Dimensional Pitch Error Compensation

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Other Functions > Compensation > Two-Dimensional (2D) Pitch Error Compensation > Homing and Two-Dimensional Pitch Error Compensation
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p_2_d_p_e__h_o_m_i_n_g.html

## Homing and Two-Dimensional Pitch Error Compensation

To prevent two-dimensional pitch error compensation from affecting the homing result, when starting a home operation for an axis with StartHome , all two-dimensional pitch error compensation channels for which the homed axis is the
compensation or reference axis are disabled.
