# ExternalLS

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Home Types > ExternalLS
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__e_l_s.html

## ExternalLS

This home type is identical to the LS home type, except the positive or negative external limit switch is searched instead of the hardware limit switch.

Homing cannot be completed if the External LS Type parameter is set to None (or if the External LS Type parameter is set to SeparatePositiveLSNegativeLS and either External Positive LS Type or External Negative LS Type , depending on the
Home Direction , is set to None ).

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
