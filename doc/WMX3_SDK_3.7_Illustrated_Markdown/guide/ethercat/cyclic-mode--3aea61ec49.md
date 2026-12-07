# Cyclic Mode

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: EtherCAT Platform > Network Define (ec_network.def) > Cyclic Mode
Scope: programming
Source: _w_m_x3__p_l_a_t_f_o_r_m__f_u_n_c__e_c__d_e_f__c_y_c_m_o_d_e.html

## Cyclic Mode

The following table contains cyclic mode operation related settings.

Name Description Valid Values Default CommCycle Communication period. 8000: 8ms 4000: 4ms 3000: 3ms 2000: 2ms 1000: 1ms 500: 500us 250: 250us 125: 125us 1000 CycleMode How many cycles after which master starts to process the sent frame. 0-3
1 TransmitTimeout The wait time before determining a packet as having timed out. >= 500, Unit: us 500

CommCycle:

Set the communication period in units of us.

```cpp
Example:
   CommCycle = 250
```

CycleMode:

Specify how many cycles after which the master starts to process the sent frame.

When CycleMode = 0, the master will wait until the frame is received or the timeout period elapses (set by TransmitTimeout with a default value of 500us) in the same cycle, and then process the received frame. When the propagation delay is
large, the master has to wait and do nothing until the frame comes back, which will leave less time for frame processing and synchronous processing of other modules.

When CycleMode is set to 1, 2 or 3, the master will send the frame and does not wait for it to come back. After the frame is sent, the master will start to process the received frame sent n (1, 2 or 3) cycle(s) ago. The frame sent in this
cycle will be processed after n (1, 2 or 3) cycle(s).

The processing for different CycleMode values is shown in the following figure:

```cpp
Example:
    CycleMode = 1
```

TransmitTimeout:

The wait time before determining a packet as having timed out and give up waiting. When this occurs, EcPlatform will consider the packet to be dropped and start the error handling.

```cpp
Example:
   TransmitTimeout = 600
```

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMX3\_PLATFORM\_FUNC\_EC\_DEF\_CYCMODE\_image0.png](../../illustrations/WMX3_PLATFORM_FUNC_EC_DEF_CYCMODE_image0.png)](../../illustrations/WMX3_PLATFORM_FUNC_EC_DEF_CYCMODE_image0.png)

WMX3\_PLATFORM\_FUNC\_EC\_DEF\_CYCMODE\_image0.png
