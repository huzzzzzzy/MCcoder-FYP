# Enabling and Disabling Pitch Error Compensation

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Pitch Error Compensation > Enabling and Disabling Pitch Error Compensation
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p__p_e__e_n_a_b_l_e.html

## Enabling and Disabling Pitch Error Compensation

Pitch error compensation is enabled by calling the SetPitchErrorCompensation function passing a PitchErrorCompensationData object with the enable parameter set to 1. Pitch error compensation will be started with the specified parameters.
Alternatively, SetPitchErrorCompensation function can be called with the enable parameter set to 0. In this case, pitch error compensation can be started by calling EnablePitchErrorCompensation .

Pitch error compensation can be disabled with the DisablePitchErrorCompensation function. When pitch error compensation is disabled, the current offset is added to the command position of the axis to prevent the axis from moving when the
offset is removed. Pitch error compensation can be enabled again with the same parameters by calling EnablePitchErrorCompensation , or the parameters can be changed by calling SetPitchErrorCompensation .

Pitch error compensation is automatically disabled after starting any homing operation. See Homing and Pitch Error Compensation for additional information.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
