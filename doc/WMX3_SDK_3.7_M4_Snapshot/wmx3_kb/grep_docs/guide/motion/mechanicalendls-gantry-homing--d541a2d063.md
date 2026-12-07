# MechanicalEndLS (Gantry Homing)

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Homing > Gantry Homing Home Types > MechanicalEndLS (Gantry Homing)
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__h_o_g__m_e_l_s__g_t.html

## MechanicalEndLS (Gantry Homing)

This home type is identical to the MechanicalEnd (Gantry Homing) home type, except there is an additional requirement that the limit switch must be on at the mechanical end. When the difference between the command position and the feedback
position exceeds Mechanical End Detection Position Difference for Mechanical End Detection Time Milliseconds time while the limit switch is on, the feedback position becomes the home position.

Compared to the MechanicalEnd (Gantry Homing) home type, this home type may help prevent the home position to be erroneously detected before reaching the mechanical end.

## State Diagram

The following state diagram shows the Home States of this homing procedure.

## State Diagram > Position Diagram

The following position diagram shows an example of the motion of the master axis during this homing procedure.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above example motion.
