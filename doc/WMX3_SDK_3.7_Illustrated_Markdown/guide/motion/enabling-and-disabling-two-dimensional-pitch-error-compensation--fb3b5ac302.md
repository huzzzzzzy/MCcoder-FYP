# Enabling and Disabling Two-Dimensional Pitch Error Compensation

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Two-Dimensional (2D) Pitch Error Compensation > Enabling and Disabling Two-Dimensional Pitch Error Compensation
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p_2_d_p_e__e_n_a_b_l_e.html

## Enabling and Disabling Two-Dimensional Pitch Error Compensation

Two-dimensional pitch error compensation is enabled by calling the Set2DPitchErrorCompensation function passing a TwoDPitchErrorCompensationData object with the enable parameter set to 1. Two-dimensional pitch error compensation will be
started with the specified parameters. Alternatively, Set2DPitchErrorCompensation function can be called with the enable parameter set to 0. In this case, two-dimensional pitch error compensation can be started by calling
Enable2DPitchErrorCompensation .

Two-dimensional pitch error compensation can be disabled with the Disable2DPitchErrorCompensation function. When two-dimensional pitch error compensation is disabled, the current offset is added to the command position of the compensation
axis to prevent the axis from moving when the offset is removed. In addition, all other two-dimensional pitch error compensation channels that use the compensation axis of the disabled channel as their reference axis will also be disabled.
Two-dimensional pitch error compensation can be enabled again with the same parameters by calling Enable2DPitchErrorCompensation , or the parameters can be changed by calling Set2DPitchErrorCompensation .

Two-dimensional pitch error compensation is automatically disabled after starting any homing operation. See Homing and Two-Dimensional Pitch Error Compensation for additional information.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
