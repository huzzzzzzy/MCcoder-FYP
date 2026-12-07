# Smoothing Override

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Interpolation > Smoothing Override
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__i_n_t__o_v_e_r_r_i_d_e__s_m_o_o_t_h_i_n_g.html

## Smoothing Override

The Smoothing interpolation override type will check the current axis position, velocity, and acceleration, and the target position of the override interpolation, and generate a smoothing segment between the current position and an
intermediate position. The axes will move from the intermediate position to the target position by linear interpolation.

The intermediate position (and hence, the length of the smoothing segment) depends on the Linear Intpl Override Smooth Percent parameter. If the linear distance from the position where the override is started to the new target position is
D, then let X = D * Linear Intpl Override Smooth Percent / 2. The intermediate position is the position after advancing X in the direction of travel when the override is started and then advancing X in the direction of the target position.

This override type is only available for linear interpolation overrides, and not circular interpolation overrides.

This interpolation override type is shown in the following figure.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_INT\_OVERRIDE\_image8.png](../../illustrations/WMXDOC_FUNC_INT_OVERRIDE_image8.png)](../../illustrations/WMXDOC_FUNC_INT_OVERRIDE_image8.png)

WMXDOC\_FUNC\_INT\_OVERRIDE\_image8.png
