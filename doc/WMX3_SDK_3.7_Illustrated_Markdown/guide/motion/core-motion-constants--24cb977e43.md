# Core Motion Constants

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Constants > Core Motion Constants
Scope: programming
Source: _w_m_x_d_o_c__c_o_n_s_t_a_n_t_s__c_o_r_e_m_o_t_i_o_n.html

## Core Motion Constants

Core Motion constants are referenced inside the Core Motion module.

For the .NET library, these constants are defined in the CoreMotionConstants class.

Constant | Type | Value | Description
maxFlightRecorderBufferSize | int | 5000 | The maximum number of cycles of data in the flight recorder.
maxInPosChannel | int | 5 | The maximum number of in position signals for each axis.
maxSyncGroup | int | 64 | The maximum number of sync groups.
maxTriggerEvents | int | 8 | The maximum number of events per trigger motion that use trigger data.
maxProfileUnsignedInput | unsigned long long int | 274877906943 | The maximum input value for profile parameters such as velocity and acceleration.
maxPvtAppendPoints | int | 4096 | The maximum number of PVT points that may be appended to a PVT sequence with a single command.
maxPvtInterpolateAppendPoints | int | 2048 | The maximum number of PVT points that may be appended to a PVT interpolation sequence with a single command.
maxPvtInterpolateAxes | int | 8 | The maximum number of axes that may be controlled by a PVT sequence.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
