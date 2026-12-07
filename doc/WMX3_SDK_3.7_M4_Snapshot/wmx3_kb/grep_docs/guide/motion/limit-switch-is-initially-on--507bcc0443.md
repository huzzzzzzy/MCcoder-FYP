# Limit Switch is Initially On

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Homing > Overview > Limit Switch is Initially On
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__i_n_i_t__t_r_i_g_g_e_r_e_d__l_s.html

## Limit Switch is Initially On

For home types that search for the limit switch, if the limit switch is already on when homing is started, the axis will reverse to clear the limit switch. The procedure for each applicable home type is as follows.

LSReverseZPulse , NearLSReverseZPulse , ExternalLSReverseZPulse , LS , NearLS , ExternalLS

If the limit switch is already triggered when homing is initiated, the axis will move in the direction opposite to the homing direction until the limit switch is off. Then, an additional Homing Reverse Distance is traveled. Then, the axis
will start the normal homing procedure.

## State Diagram

The following state diagram shows the procedure when the limit switch is on at the start of homing for all of the above home types.

## State Diagram > Position Diagram

The following position diagram shows the movement of the axis when the limit switch is on at the start of homing.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above motion.
