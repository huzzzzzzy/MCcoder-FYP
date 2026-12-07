# Limit Switch is Initially On

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Overview > Limit Switch is Initially On
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__i_n_i_t__t_r_i_g_g_e_r_e_d__l_s.html

## Limit Switch is Initially On

For home types that search for the limit switch, if the limit switch is already on when homing is started, the axis will reverse to clear the limit switch. The procedure for each applicable home type is as follows.

LSReverseZPulse , NearLSReverseZPulse , ExternalLSReverseZPulse , LS , NearLS , ExternalLS

If the limit switch is already triggered when homing is initiated, the axis will move in the direction opposite to the homing direction until the limit switch is off. Then, an additional Homing Reverse Distance is traveled. Then, the axis
will start the normal homing procedure.

## State Diagram

The following state diagram shows the procedure when the limit switch is on at the start of homing for all of the above home types.

## State Diagram > Position Diagram

The following position diagram shows the movement of the axis when the limit switch is on at the start of homing.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above motion.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_HOM\_SEC2\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image1.png)

WMXDOC\_FUNC\_HOM\_SEC2\_image1.png

[![WMXDOC\_FUNC\_HOM\_SEC2\_image3.png](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image3.png)](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image3.png)

WMXDOC\_FUNC\_HOM\_SEC2\_image3.png

[![WMXDOC\_FUNC\_HOM\_SEC2\_image5.png](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image5.png)](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image5.png)

WMXDOC\_FUNC\_HOM\_SEC2\_image5.png
