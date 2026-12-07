# Platform Setting Overview

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Setup Guide > WMX3 Configuration > Platform Setting > Platform Setting Overview
Scope: auxiliary
Manual version: 3.6u1
Source: _w_m_x_d_o_c__s_e_t_u_p__w_m_x3__p_l_a_t_f_o_r_m__o_v_e_r_v_i_e_w.html

## Platform Setting Overview

If a communication platform such as EtherCAT is selected in the module configuration instead of a simulator platform to connect to I/O and servos, it is necessary to generate a network configuration file and a communication configuration
file with the slaves.

Those settings include basic settings such as the communication cycle and determining what objects the platform will provide to the motion module in real time.

The objects that can be controlled by the motion module are limited to those objects that are supported by all slaves, the platform, and the motion module and mapped to cyclic data.

Objects not controlled by the motion module can generally be accessed via the platform's asynchronous communication API.

See the Platforms section for detailed specifications.
