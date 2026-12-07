# Hot Connect

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: EtherCAT Platform > Network Define (ec_network.def) > Hot Connect
Scope: programming
Source: _w_m_x3__p_l_a_t_f_o_r_m__f_u_n_c__e_c__d_e_f__h_c.html

## Hot Connect

Hot Connect is an EtherCAT feature for changing topologies while the system is operating without requesting to stop communication.

The following table contains Hot Connect operation related settings.

Name Description Valid Values Default TurnOffOnTopoChange Automatically stop communication when the topology of the network changes while in the communicating state. 0: Off 1: On 0 HaltOnReverseSlave When the networks information are
different from the ones defined by user, the communication cannot be start. 0: Off 1: On 0

TurnOffOnTopoChange:

Automatically stop communication when the topology of the network changes while in the communicating state.

```cpp
Example:
   TurnOffOnTopoChange = 1
```

HaltOnReverseSlave:

Start communication will fail if a reversed connected slave is detected. A slave is considered as reversed connected when:

1) A frame does not pass the PU (Processing Unit) which is logically located between port 0 and port 3 when this frame passes through this slave for the first time. 2) When only one port is connected but the connected port is not port 0.

Following are the examples of reversed slave:

1) Slave 2 is reversed connected.

2) Slave 3 is reversed connected.

```cpp
Example:
   HaltOnReverseSlave = 1
```

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMX3\_PLATFORM\_FUNC\_EC\_DEF\_HC\_image0.png](../../illustrations/WMX3_PLATFORM_FUNC_EC_DEF_HC_image0.png)](../../illustrations/WMX3_PLATFORM_FUNC_EC_DEF_HC_image0.png)

WMX3\_PLATFORM\_FUNC\_EC\_DEF\_HC\_image0.png

[![WMX3\_PLATFORM\_FUNC\_EC\_DEF\_HC\_image1.png](../../illustrations/WMX3_PLATFORM_FUNC_EC_DEF_HC_image1.png)](../../illustrations/WMX3_PLATFORM_FUNC_EC_DEF_HC_image1.png)

WMX3\_PLATFORM\_FUNC\_EC\_DEF\_HC\_image1.png
