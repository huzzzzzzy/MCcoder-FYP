# MechanicalEndDetection

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Homing > Home Types > MechanicalEndDetection
Scope: programming
Manual version: 3.6u1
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
