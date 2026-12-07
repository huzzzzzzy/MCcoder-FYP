# TouchProbe (Gantry Homing)

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Gantry Homing Home Types > TouchProbe (Gantry Homing)
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_g__t_p__g_t.html

## TouchProbe (Gantry Homing)

The homing procedure depends on the value of the Gantry Homing Use Slave Touch Probe parameter.

Use Slave Touch Probe | Procedure
Disabled | The master axis will search for the touch probe in the homing direction, and sets the latched touch probe position as the home position. The slave axes will maintain the sync offset with the master axis and set their home
positions to the master axis home position.
Enabled | The master axis and all slave axes will search for their own touch probe in the homing direction. After all axes have found their touch probe positions, synchronization is released and each axis moves to its own latched touch
probe position plus its Home Shift Distance .

See Sync Homing for additional information regarding how to measure the appropriate values for the Home Shift Distance of each axis to minimize gantry skew.

## State Diagram

The following state diagram shows the Home States of this homing procedure.

## State Diagram > Position Diagram

The following position diagram shows an example of the motion of the master axis during this homing procedure.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above example motion.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_HOM\_TP\_GT\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_TP_GT_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_TP_GT_image0.png)

WMXDOC\_FUNC\_HOM\_TP\_GT\_image0.png

[![WMXDOC\_FUNC\_HOM\_TP\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_TP_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_TP_image1.png)

WMXDOC\_FUNC\_HOM\_TP\_image1.png

[![WMXDOC\_FUNC\_HOM\_TP\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_TP_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_TP_image2.png)

WMXDOC\_FUNC\_HOM\_TP\_image2.png
