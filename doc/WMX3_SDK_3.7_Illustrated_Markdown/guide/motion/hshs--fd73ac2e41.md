# HSHS

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Home Types > HSHS
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__h_s_h_s.html

## HSHS

When the home type is HSHS , the axis will search for the home switch in the homing direction at the Fast Homing Velocity . After detecting the home switch, the axis stops and reverses direction to search for the falling edge of the home
switch, and then moves an additional Homing Reverse Distance . Afterwards, the axis will search for the home switch again at the Slow Homing Velocity .

The first home switch search is intended to find the general position of the home switch at a high velocity, and the second home switch search is intended to find a more precise position of the home switch at a slower velocity.

If the limit switch is found before the home switch, the axis will reverse to find the falling edge of the home switch (see Limit Switches During Homing ).

If the home switch is on at the beginning of homing, the axis will reverse to find the falling edge of the home switch (see Home Switch is Initially On ).

## State Diagram

The following state diagram shows the Home States of this homing procedure.

## State Diagram > Position Diagram

The following position diagram shows an example of the motion of the axis during this homing procedure.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above example motion.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_HOM\_HSHS\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_HSHS_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_HSHS_image0.png)

WMXDOC\_FUNC\_HOM\_HSHS\_image0.png

[![WMXDOC\_FUNC\_HOM\_HSHS\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_HSHS_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_HSHS_image1.png)

WMXDOC\_FUNC\_HOM\_HSHS\_image1.png

[![WMXDOC\_FUNC\_HOM\_HSHS\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_HSHS_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_HSHS_image2.png)

WMXDOC\_FUNC\_HOM\_HSHS\_image2.png
