# MechanicalEndDetectionReverseZPulse (Gantry Homing)

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Gantry Homing Home Types > MechanicalEndDetectionReverseZPulse (Gantry Homing)
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_g__m_e_r_i_p__g_t.html

## MechanicalEndDetectionReverseZPulse (Gantry Homing)

The homing procedure depends on the values of the Gantry Homing Use Slave HS and Gantry Homing Use Slave Mechanical End parameters.

Use Slave HS | Use Slave Mechanical End | Procedure
Disabled | Disabled | The master axis will search for the mechanical end in the homing direction. The command position will start to deviate from the feedback position when the master axis reaches the mechanical end. When the difference
between the command position and the feedback position exceeds Mechanical End Detection Position Difference for Mechanical End Detection Time Milliseconds time, the master axis will stop and search for the Z-pulse in the reverse direction.
The position of the first Z-pulse that is found becomes the home position. The slave axes will maintain the sync offset with the master axis and set their home positions to the master axis home position.
Enabled | Disabled | The master axis and slave axes will search for their mechanical end in the homing direction. When the difference between the command position and the feedback position of an axis exceeds the Mechanical End Detection
Position Difference of that axis for the Mechanical End Detection Time Milliseconds time of that axis, the feedback position is considered the mechanical end. After all axes have found their mechanical end, the axes will stop and the master
axis will search for the Z-pulse in the reverse direction. The position of the first Z-pulse that is found becomes the home position. The slave axes will maintain the sync offset with the master axis and set their home positions to the
master axis home position.
Disabled | Enabled | The master axis will search for the mechanical end in the homing direction. The command position will start to deviate from the feedback position when the master axis reaches the mechanical end. When the difference
between the command position and the feedback position exceeds Mechanical End Detection Position Difference for Mechanical End Detection Time Milliseconds time, the master axis and slave axes will stop and search for their Z-pulse in the
reverse direction. After all axes have found their Z-pulse, synchronization is released and each axis moves to its own Z-pulse position plus its Home Shift Distance .
Enabled | Enabled | The master axis and slave axes will search for their mechanical end in the homing direction. When the difference between the command position and the feedback position of an axis exceeds the Mechanical End Detection
Position Difference of that axis for the Mechanical End Detection Time Milliseconds time of that axis, the feedback position is considered the mechanical end. After all axes have found their mechanical end, the axes will stop and search for
their Z-pulse in the reverse direction. After all axes have found their Z-pulse, synchronization is released and each axis moves to its own Z-pulse position plus its Home Shift Distance .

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

[![WMXDOC\_FUNC\_HOM\_MERIP\_GT\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_MERIP_GT_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_MERIP_GT_image0.png)

WMXDOC\_FUNC\_HOM\_MERIP\_GT\_image0.png

[![WMXDOC\_FUNC\_HOM\_MERIP\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_MERIP_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_MERIP_image1.png)

WMXDOC\_FUNC\_HOM\_MERIP\_image1.png

[![WMXDOC\_FUNC\_HOM\_MERIP\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_MERIP_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_MERIP_image2.png)

WMXDOC\_FUNC\_HOM\_MERIP\_image2.png
