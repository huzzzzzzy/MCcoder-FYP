# Overview

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: General Programming Guideline > Architecture > Devices > Overview
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__a_r_c_h_i_t_e_c_t_u_r_e__d_e_v_i_c_e__o_v_e_r_v_i_e_w.html

## Overview

In WMX3, user applications communicate with the WMX3 engine and each module through devices . The API function CreateDevice is called to create a new device. Through the device, the command from an API is sent to the WMX3 engine and the
processing result is received.

Depending on the command type, a command could be processed immediately by the API process thread or added to an API queue to wait to be processed by an execution thread. In the latter case, if the device needs the processing result before
continuing execution, it will block until an execution thread finishes processing the command and returns the result. Otherwise, the device will continue execution and leave the execution threads to process the command. In this case, the
error code will be put into an error log buffer so that it can be retrieved later.

The following diagram shows the flow of data between devices and API execution threads.
