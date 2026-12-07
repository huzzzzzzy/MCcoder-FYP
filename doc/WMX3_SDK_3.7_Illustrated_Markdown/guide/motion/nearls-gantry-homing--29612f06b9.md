# NearLS (Gantry Homing)

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Gantry Homing Home Types > NearLS (Gantry Homing)
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_g__n_l_s__g_t.html

## NearLS (Gantry Homing)

This home type is identical to the LS (Gantry Homing) home type, except the positive or negative near limit switch is searched instead of the hardware limit switch.

Homing cannot be completed if the Near LS Type parameter is set to None (or if the Near LS Type parameter is set to SeparatePositiveLSNegativeLS and either Near Positive LS Type or Near Negative LS Type , depending on the Home Direction ,
is set to None ) for any of the near limit switches that will be used during homing.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
