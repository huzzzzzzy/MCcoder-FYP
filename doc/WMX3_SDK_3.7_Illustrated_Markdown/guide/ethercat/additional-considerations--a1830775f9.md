# Additional Considerations

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: EtherCAT Platform > Additional Considerations
Scope: programming
Source: _w_m_x3__p_l_a_t_f_o_r_m__f_u_n_c__e_c__a_d_d_l__c_o_n_s_i_d_e_r.html

## Regarding Hardware Touch Probes and Z-Pulse Homing

For the EtherCAT platform, the hardware touch probe shares the same channels as the Z-pulse used in homing. For this reason, when using a hardware touch probe while performing homing using the Z-pulse, the channels must be separated. The
Z-pulse uses channel 0, so the hardware touch probe must use channel 1 (specify 1 to the channel argument when calling the SetHardwareTouchProbe function). In this case, the ENI file must be configured so that channel 1 data can be
transferred.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
