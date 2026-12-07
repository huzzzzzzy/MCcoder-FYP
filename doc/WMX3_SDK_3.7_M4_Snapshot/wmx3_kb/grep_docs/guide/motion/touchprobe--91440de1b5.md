# TouchProbe

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Homing > Home Types > TouchProbe
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__t_p.html

## TouchProbe

When the home type is TouchProbe , the axis will search for the touch probe in the homing direction, and sets the latched touch probe position as the home position.

The touch probe position is latched by the servo drive, and is typically more precise than home positions obtained by home switch or limit switch homing.

## State Diagram

The following state diagram shows the Home States of this homing procedure.

## State Diagram > Position Diagram

The following position diagram shows an example of the motion of the axis during this homing procedure.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above example motion.
