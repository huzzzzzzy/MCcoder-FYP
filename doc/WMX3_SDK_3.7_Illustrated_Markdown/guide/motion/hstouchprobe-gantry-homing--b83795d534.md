# HSTouchProbe (Gantry Homing)

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Gantry Homing Home Types > HSTouchProbe (Gantry Homing)
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_g__h_s_t_p__g_t.html

## HSTouchProbe (Gantry Homing)

The homing procedure depends on the values of the Gantry Homing Use Slave HS and Gantry Homing Use Slave Touch Probe parameters.

Use Slave HS | Use Slave Touch Probe | Procedure
Disabled | Disabled | The master axis will search for the home switch in the homing direction at the Fast Homing Velocity . After detecting the home switch, the axis stops and reverses direction to search for the falling edge of the home
switch, and then moves and additional Homing Reverse Distance . Afterwards, the master axis will search for the touch probe at the Slow Homing Velocity in the homing direction. The latched touch probe position becomes the home position. The
slave axes will maintain the sync offset with the master axis and set their home positions to the master axis home position.
Enabled | Disabled | The master axis and slave axes will search for their home switch in the homing direction at the Fast Homing Velocity . After all home switches are found, the axes reverse direction and search for the falling edges of
their home switches. After all falling edges are found, the axes move an additional Homing Reverse Distance in the reverse direction. Afterwards, the master axis will search for the touch probe at the Slow Homing Velocity in the homing
direction. The latched touch probe position becomes the home position. The slave axes will maintain the offset with the master axis and set their home positions to the master axis home position.
Disabled | Enabled | The master axis will search for the home switch in the homing direction at the Fast Homing Velocity . After detecting the home switch, the axis stops and reverses direction to search for the falling edge of the home
switch, and then moves and additional Homing Reverse Distance . Afterwards, the master axis and slave axes search for their touch probe at the Slow Homing Velocity in the homing direction. After all axes have found their touch probe,
synchronization is released and each axis moves to its own latched touch probe position plus its Home Shift Distance .
Enabled | Enabled | The master axis and slave axes will search for their home switch in the homing direction at the Fast Homing Velocity . After all home switches are found, the axes reverse direction and search for the falling edges of
their home switches. After all falling edges are found, the axes move an additional Homing Reverse Distance in the reverse direction. Afterwards, the axes search for their touch probe at the Slow Homing Velocity in the homing direction.
After all axes have found their touch probe, synchronization is released and each axis moves to its own latched touch probe position plus its Home Shift Distance .

If the limit switch of any of the axes is triggered, all sync axes will reverse to find the falling edges of all home switches. Homing will continue only after the falling edges of all home switches have been found. (Also see Limit Switches
During Homing .)

If the home switch is on at the beginning of homing for one or more sync axes, and the Gantry Homing Use Slave HS parameter is enabled, all sync axes will reverse synchronously until all home switches are off. Then, an additional Homing
Reverse Distance is traveled. Then, the axes will continue the normal homing procedure starting from the second touch probe search. (Also see Home Switch is Initially On .)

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

[![WMXDOC\_FUNC\_HOM\_HSTP\_GT\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_HSTP_GT_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_HSTP_GT_image0.png)

WMXDOC\_FUNC\_HOM\_HSTP\_GT\_image0.png

[![WMXDOC\_FUNC\_HOM\_HSTP\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_HSTP_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_HSTP_image1.png)

WMXDOC\_FUNC\_HOM\_HSTP\_image1.png

[![WMXDOC\_FUNC\_HOM\_HSTP\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_HSTP_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_HSTP_image2.png)

WMXDOC\_FUNC\_HOM\_HSTP\_image2.png
