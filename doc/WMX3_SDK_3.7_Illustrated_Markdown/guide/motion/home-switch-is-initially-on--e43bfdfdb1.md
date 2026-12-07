# Home Switch is Initially On

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Overview > Home Switch is Initially On
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__i_n_i_t__t_r_i_g_g_e_r_e_d__h_s.html

## Home Switch is Initially On

For home types that search for the home switch, if the home switch is already on when homing is started, the axis will reverse to clear the home switch. The procedure for each applicable home type is as follows.

HS , HSZPulse , HSReverseZPulse

If the home switch is already triggered when homing is initiated, the axis will move in the direction opposite to the homing direction until the home switch is off. Then, an additional Homing Reverse Distance is traveled. Then, the axis
will start the normal homing procedure.

HSHS

If the home switch is already triggered when homing is initiated, the axis will move in the direction opposite to the homing direction until the home switch is off. Then, an additional Homing Reverse Distance is traveled. Then, the axis
will start the second home switch search.

HSTouchProbe

If the home switch is already triggered when homing is initiated, the axis will move in the direction opposite to the homing direction until the home switch is off. Then, an additional Homing Reverse Distance is traveled. Then, the axis
will start the touch probe search.

HSOff , HSOffZPulse , HSOffReverseZPulse

If the home switch is already triggered when homing is initiated, the homing procedure will start normally and the axis will search for the falling edge of the home switch in the homing direction.

However, if executing gantry homing (see Gantry Homing ), and if the home switch is already triggered for one or more but not all of the sync axes when homing is initiated, and the Gantry Homing Use Slave HS parameter is enabled, the axes
will move in the direction opposite to the homing direction until all home switches are off. Then, an additional Homing Reverse Distance is traveled. Then, the axes will start the normal homing procedure.

## State Diagram

The following state diagram shows the procedure when the home switch is on at the start of homing for all of the above home types.

## State Diagram > Position Diagram

The following position diagram shows the movement of the axis when the home switch is on at the start of homing.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above motion.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_HOM\_SEC2\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image0.png)

WMXDOC\_FUNC\_HOM\_SEC2\_image0.png

[![WMXDOC\_FUNC\_HOM\_SEC2\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image2.png)

WMXDOC\_FUNC\_HOM\_SEC2\_image2.png

[![WMXDOC\_FUNC\_HOM\_SEC2\_image4.png](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image4.png)](../../illustrations/WMXDOC_FUNC_HOM_SEC2_image4.png)

WMXDOC\_FUNC\_HOM\_SEC2\_image4.png
