# ZPulse (Gantry Homing)

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Gantry Homing Home Types > ZPulse (Gantry Homing)
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_g__i_p__g_t.html

## ZPulse (Gantry Homing)

The homing procedure depends on the value of the Gantry Homing Use Slave Z-Pulse parameter.

Use Slave Z-Pulse | Procedure
Disabled | The master axis will search for the Z-pulse (index pulse) in the homing direction, and sets the position of the first Z-pulse found as the home position. The slave axes will maintain the sync offset with the master axis and set
their home positions to the master axis home position.
Enabled | The master axis and all slave axes will search for their own Z-pulse (index pulse) in the homing direction. After all axes have found their Z-pulse, synchronization is released and each axis moves to its own Z-pulse position plus
its Home Shift Distance .

See Sync Homing for additional information regarding how to measure the appropriate values for the Home Shift Distance of each axis to minimize gantry skew.

## State Diagram

The following state diagram shows the Home States of this homing procedure.

## State Diagram > Position Diagram

The following position diagram shows an example of the motion of the master axis during the homing procedure.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above example motion.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_HOM\_IP\_GT\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_IP_GT_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_IP_GT_image0.png)

WMXDOC\_FUNC\_HOM\_IP\_GT\_image0.png

[![WMXDOC\_FUNC\_HOM\_IP\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_IP_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_IP_image1.png)

WMXDOC\_FUNC\_HOM\_IP\_image1.png

[![WMXDOC\_FUNC\_HOM\_IP\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_IP_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_IP_image2.png)

WMXDOC\_FUNC\_HOM\_IP\_image2.png
