# Enabling EcPlatform

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: EtherCAT Platform > Enabling EcPlatform
Scope: programming
Source: _w_m_x3__p_l_a_t_f_o_r_m__f_u_n_c__e_c__u_s_e.html

## Enabling EcPlatform

To enable EcPlatform, modify the Module.ini file and make sure EcPlatform.rtdll exists as a valid [Platform x] section setting.

"Location" indicates the folder where the EcPlatform.rtdll is located. "DllName" indicates the rtdll file name. "Disable" should be set to 0 to enable this platform rtdll.

To use the EtherCAT DC (Distributed Clock) signal as the interrupt process, an interrupt must be assigned to EcPlatform. Interrupts are assigned to non-disabled, non-suspended platforms in the order of their definition in Module.ini (see
Module.ini ).

Example:

-----------------—Module.ini-----------------— MessageLevel = 0 PrintLog = 0 [Platform 0 ] Location = .\platform\ethercat\ DllName = EcPlatform.rtdll disable = 0 [Platform 1] Location = .\platform\simu\ DllName = SimuPlatform.rtdll disable
= 0 ... -------------------------------------------------—

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
