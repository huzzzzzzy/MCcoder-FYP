# MechanicalEnd (Gantry Homing)

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Gantry Homing Home Types > MechanicalEnd (Gantry Homing)
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_g__m_e__g_t.html

## MechanicalEnd (Gantry Homing)

The homing procedure depends on the value of the Gantry Homing Use Slave Mechanical End parameter.

Use Slave Mechanical End | Procedure
Disabled | The master axis will search for the mechanical end in the homing direction. The command position will start to deviate from the feedback position when the master axis reaches the mechanical end. When the difference between the
command position and the feedback position exceeds Mechanical End Detection Position Difference for Mechanical End Detection Time Milliseconds time, the feedback position becomes the home position. Each slave axis will set its feedback
position at this time as the home position.
Enabled | The master axis and slave axes will search for their mechanical end in the homing direction. When the difference between the command position and the feedback position of an axis exceeds the Mechanical End Detection Position
Difference of that axis for the Mechanical End Detection Time Milliseconds time of that axis, the feedback position becomes the home position. After all axes have found their mechanical end, synchronization is released and each axis moves
to its own home position plus its Home Shift Distance .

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

[![WMXDOC\_FUNC\_HOM\_ME\_GT\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_ME_GT_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_ME_GT_image0.png)

WMXDOC\_FUNC\_HOM\_ME\_GT\_image0.png

[![WMXDOC\_FUNC\_HOM\_ME\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_ME_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_ME_image1.png)

WMXDOC\_FUNC\_HOM\_ME\_image1.png

[![WMXDOC\_FUNC\_HOM\_ME\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_ME_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_ME_image2.png)

WMXDOC\_FUNC\_HOM\_ME\_image2.png
