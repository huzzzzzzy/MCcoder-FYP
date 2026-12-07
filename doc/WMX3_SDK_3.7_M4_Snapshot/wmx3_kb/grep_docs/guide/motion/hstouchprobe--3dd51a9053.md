# HSTouchProbe

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Homing > Home Types > HSTouchProbe
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__h_s_t_p.html

## HSTouchProbe

When the home type is HSTouchProbe , the axis will search for the home switch in the homing direction. After detecting the home switch, the axis stops and reverses direction to search for the falling edge of the home switch, and then moves
an additional Homing Reverse Distance . Afterward, the axis will search for the touch probe in the homing direction.

If the limit switch is found before the home switch, the axis will reverse to find the falling edge of the home switch (see Limit Switches During Homing ).

If the home switch is on at the beginning of homing, the axis will reverse to find the falling edge of the home switch (see Home Switch is Initially On ).

## State Diagram

The following state diagram shows the Home States of this homing procedure.

## State Diagram > Position Diagram

The following position diagram shows an example of the motion of the axis during this homing procedure.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above example motion.
