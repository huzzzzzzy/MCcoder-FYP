# Home Types

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Overview > Home Types
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__h_o_m_e__t_y_p_e__o_v_e_r_v_i_e_w.html

## Home Types

Home types can be categorized by the source of the home position as shown in the following table.

Home types that calculate the home position from the latched encoder position have higher precision, as the home position is detected by the servo. Home types that use the feedback position have a relatively lower precision that is affected
by the homing speed and the cycle time.

Source | Applicable Home Types | Precision | Explanation
Z-Pulse | ZPulse , HSZPulse , HSReverseZPulse , HSOffZPulse , HSOffReverseZPulse , LSReverseZPulse , NearLSReverseZPulse , ExternalLSReverseZPulse | High | The latched encoder position when the Z-pulse is found is used to calculate the home
position.
Touch Probe | TouchProbe , HSTouchProbe | High | The latched encoder position when the touch probe is detected is used to calculate the home position.
Home Switch | HS , HSHS , HSOff | Low | The feedback position when the home switch is detected is used as the home position.
Limit Switch | LS , NearLS , ExternalLS | Low | The feedback position when the limit switch is detected is used as the home position.
Mechanical End | MechanicalEndDetection , MechanicalEndDetectionHS , MechanicalEndDetectionLS , MechanicalEndDetectionReverseZPulse | Semi-low | The feedback position when the axis cannot move any more at the mechanical end is used as the
home position.
Current Position | CurrentPos | Low | The current feedback position is used as the home position.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
