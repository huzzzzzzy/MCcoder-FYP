# Compensation Constants

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Constants > Compensation Constants
Scope: programming
Source: _w_m_x_d_o_c__c_o_n_s_t_a_n_t_s__c_o_m_p_e_n_s_a_t_i_o_n.html

## Compensation Constants

Compensation constants are referenced inside the Compensation module.

For the .NET library, these constants are defined in the CompensationConstants class.

Constant | Type | Value | Description
maxPitchErrorCompPoints | int | 1024 | The maximum number of pitch error compensation points per axis.
maxPitchErrorCompFreePositionRangeMultiplier | int | 40000 | The maximum range in free position mode of pitch error compensation as a multiple of the two closest pitch positions.
max2dPitchErrorCompPoints | int | 512 | The maximum number of two-dimensional pitch error compensation points per axis.
max2dPitchErrorCompChannel | int | 32 | The maximum number of two-dimensional pitch error compensation channels.
max2dPitchErrorCompFreePositionRangeMultiplier | int | 40000 | The maximum range in free position mode of two-dimensional pitch error compensation as a multiple of the two closest pitch positions.
maxSizeSet2dPitchErrorCompValue | int | 62 | Reserved.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
