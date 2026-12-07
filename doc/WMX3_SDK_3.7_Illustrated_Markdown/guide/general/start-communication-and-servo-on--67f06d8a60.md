# Start Communication and Servo On

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: General Programming Guideline > Architecture > Start Communication and Servo On
Scope: programming
Source: _w_m_x_d_o_c__a_r_c_h_i_t_e_c_t_u_r_e__c_o_m_m__s_e_r_v_o_o_n.html

## Start Communication and Servo On

Cyclic communication with the servo network is started with the StartCommunication function. Calling this function will attempt to start communication with the network using the parameters set in Module.ini , the Network Definition files,
and the RtxTcpIp.ini files.

Once communication has been established, the Engine State status returned by the GetStatus function will be set to Communicating .

When communication is started for the first time after starting the engine, the home position will be 0 and the position feedback ( Actual Pos ) will be equal to the Encoder Feedback position (divided by the Gear Ratio ).

Communication can be stopped with the StopCommunication function.

When communication is started, all servos will be in servo off state. Whether the servo is on or off can be checked with the Servo On status returned by the GetStatus function. The servo can be turned on or off with the SetServoOn function.

The servo only follows position commands ( Pos Cmd ) while it is on. While the servo is off, the position command is set equal to the position feedback every cycle. Therefore, when the axis is moved by hand while the servo is off and then
turned on, the position command will be equal to the position feedback just before the servo is turned on.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
