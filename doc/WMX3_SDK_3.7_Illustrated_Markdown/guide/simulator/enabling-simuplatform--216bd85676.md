# Enabling SimuPlatform

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Simulator Platform > Enabling SimuPlatform
Scope: programming
Source: _w_m_x3__p_l_a_t_f_o_r_m__f_u_n_c__s_i_m_u__u_s_e.html

## Enabling SimuPlatform

To enable SimuPlatform, modify the Module.ini file and make sure SimuPlatform.rtdll exists as a valid [Platform x] section setting.

"Location" indicates the folder where the SimuPlatform.rtdll is located. "DllName" indicates the rtdll file name. "Disable" should be set to 0 to enable this platform rtdll.

To use the timer of SimuPlatform as the interrupt process, an interrupt must be assigned to SimuPlatform. Interrupts are assigned to non-disabled, non-suspended platforms in the order of their definition in Module.ini (see Module.ini ).

By default, SimuPlatform will set all unassigned axes as virtual axes (UserDef = 0). To avoid setting all axes to virtual axes when using the simulator platform together with a non-simulator platform, define SimuPlatform after the
non-simulator platform in the Modules.ini file. If SimuPlatform is defined earlier in the Modules.ini file, use UserDef to set only the necessary axes as virtual axes. When multiple interrupts are defined, simulator platforms in earlier
interrupts will set axes before platforms in later interrupts. To avoid a simulator interrupt in an earlier interrupt from assigning all remaining axes as virtual axes, use UserDef (see Masters ).

Example: Replace "xxx" with the platform in use.

-----------------—Module.ini-----------------— MessageLevel = 0 PrintLog = 0 [Platform 0] Location = .\platform\xxx\ DllName = xxx.rtdll disable = 0 [Platform 1 ] Location = .\platform\simu\ DllName = SimuPlatform.rtdll disable = 0 ...
-------------------------------------------------—

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
