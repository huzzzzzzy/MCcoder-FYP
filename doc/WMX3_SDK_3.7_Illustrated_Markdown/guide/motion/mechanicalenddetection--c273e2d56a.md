# MechanicalEndDetection

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Home Types > MechanicalEndDetection
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__m_e.html

## MechanicalEndDetection

When the home type is MechanicalEndDetection , the axis will search for the mechanical end in the homing direction. When the axis pushes against the mechanical end, the feedback position will stop changing but the command position will
continue to change. When the difference between the command position and the feedback position exceeds Mechanical End Detection Position Difference for Mechanical End Detection Time Milliseconds time, the feedback position becomes the home
position.

## State Diagram

The following state diagram shows the Home States of this homing procedure.

## State Diagram > Position Diagram

The following position diagram shows an example of the motion of the axis during this homing procedure.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above example motion.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_HOM\_ME\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_ME_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_ME_image0.png)

WMXDOC\_FUNC\_HOM\_ME\_image0.png

[![WMXDOC\_FUNC\_HOM\_ME\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_ME_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_ME_image1.png)

WMXDOC\_FUNC\_HOM\_ME\_image1.png

[![WMXDOC\_FUNC\_HOM\_ME\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_ME_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_ME_image2.png)

WMXDOC\_FUNC\_HOM\_ME\_image2.png
