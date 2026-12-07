# NearLSReverseZPulse

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Home Types > NearLSReverseZPulse
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__n_l_s_r_z_p.html

## NearLSReverseZPulse

This home type is identical to the LSReverseZPulse home type, except the positive and negative near limit switches are searched instead of the hardware limit switch.

Homing cannot be completed if the Near LS Type parameter is set to None (or if the Near LS Type parameter is set to SeparatePositiveLSNegativeLS and either Near Positive LS Type or Near Negative LS Type , depending on the Home Direction ,
is set to None ).

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
