# LS (Gantry Homing)

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Gantry Homing Home Types > LS (Gantry Homing)
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_g__l_s__g_t.html

## LS (Gantry Homing)

The homing procedure depends on the value of the Gantry Homing Use Slave LS parameter.

Use Slave LS | Procedure
Disabled | The master axis will search for the limit switch in the homing direction. After detecting the limit switch, the master axis stops and reverses direction to search for the falling edge of the limit switch. The master axis will set
the feedback position on the cycle that the falling edge of the limit switch was found as the home position. Each slave axis will set its feedback position at this time as the home position.
Enabled | The master axis and slave axes will search for their limit switch in the homing direction. After all limit switches are found, the axes reverse direction to search for the falling edge of their limit switches. Each axis sets the
feedback position on the cycle that the falling edge of its limit switch was found as its home position. After all axes have found their home position, synchronization is released and each axis moves to its own home position plus its Home
Shift Distance .

If the limit switch is on at the beginning of homing for one or more sync axes, and the Gantry Homing Use Slave LS parameter is enabled, all sync axes will reverse synchronously until all limit switches are off. Then, an additional Homing
Reverse Distance is traveled. Then, the axes will start the normal homing procedure. (Also see Limit Switch is Initially On .)

Homing can still be completed even if the LS Type parameter is set to None for the limit switches that will be used during homing.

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

[![WMXDOC\_FUNC\_HOM\_LS\_GT\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_LS_GT_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_LS_GT_image0.png)

WMXDOC\_FUNC\_HOM\_LS\_GT\_image0.png

[![WMXDOC\_FUNC\_HOM\_LS\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_LS_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_LS_image1.png)

WMXDOC\_FUNC\_HOM\_LS\_image1.png

[![WMXDOC\_FUNC\_HOM\_LS\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_LS_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_LS_image2.png)

WMXDOC\_FUNC\_HOM\_LS\_image2.png
