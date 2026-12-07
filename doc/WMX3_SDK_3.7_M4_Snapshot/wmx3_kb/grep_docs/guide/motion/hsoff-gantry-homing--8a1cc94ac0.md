# HSOff (Gantry Homing)

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Homing > Gantry Homing Home Types > HSOff (Gantry Homing)
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__h_o_g__h_s_o_f_f__g_t.html

## HSOff (Gantry Homing)

The homing procedure depends on the value of the Gantry Homing Use Slave HS parameter.

Use Slave HS | Procedure
Disabled | The master axis will search for the falling edge of the home switch in the homing direction, and sets the feedback position on the cycle that the falling edge of the home switch was found as the home position. Each slave axis
will set its feedback position at this time as the home position.
Enabled | The master axis and all slave axes will search for their own falling edge of the home switch in the homing direction. Each axis sets the feedback position on the cycle that its falling edge of the home switch was found as its home
position. After all axes have found their falling edge of the home switch, synchronization is released and each axis moves to its own home position plus its Home Shift Distance .

If the limit switch of any of the axes is triggered, all sync axes will reverse to find the falling edges of all home switches in the reverse direction. Homing will continue only after the falling edges of all home switches have been found.
(Also see Limit Switches During Homing .)

If the home switch is on at the beginning of homing for one or more but not all of the sync axes, and the Gantry Homing Use Slave HS parameter is enabled, all sync axes will reverse synchronously until all home switches are off. Then, an
additional Homing Reverse Distance is traveled. Then, the axes will start the normal homing procedure. (Also see Home Switch is Initially On .)

See Sync Homing for additional information regarding how to measure the appropriate values for the Home Shift Distance of each axis to minimize gantry skew.

## State Diagram

The following state diagram shows the Home States of this homing procedure.

## State Diagram > Position Diagram

The following position diagram shows an example of the motion of the master axis during this homing procedure.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above example motion.

## State Diagram > Position Diagram - Home Switch is Initially On

The following position diagram shows an example of the motion of the master axis if the home switch is on at the beginning of homing.

## State Diagram > Profile - Home Switch is Initially On

The following are the velocity and acceleration plots for the above example motion.
