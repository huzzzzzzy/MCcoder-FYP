# Overview of the Architecture

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: General Programming Guideline > Architecture > Overview of the Architecture
Scope: programming
Source: _w_m_x_d_o_c__a_r_c_h_i_t_e_c_t_u_r_e__o_v_e_r_v_i_e_w.html

## Overview of the Architecture

WMX3 provides a flexible architecture in which it is easy to develop a new function or extend an existing function. All functions are implemented in rtdlls that can be loaded to use the contained functions.

Modules that will not be used can be disabled to save system resources.

Advantages of the WMX3 architecture include:

Function improvements and issue fixes do not require a whole system update every time.

Load a different platform module to change to a different communication protocol with no changes to the user application.

Multiple platform modules can be loaded to implement hybrid communication protocols in the same system.

Easy to implement specialized control functions by developing a user rtdll. WMX3 provides pre-defined interfaces which the developer can fill with their code, and the code will be executed by the system at the appropriate timing. The
developer can focus on the important code without caring too much about system details. (The user rtdll development library is an optional component.)

Modules can exchange data with other modules at high speed.

The following diagrams show the overall flow of data in the WMX3 architecture.

The case in which WMX3 is operated from a user application on the non real-time os and WMX3 engine runs on real-time os:

The case in which WMX3 is operated from a user application on the real-time os:

The case in which WMX3 is operated from a user application on the non real-time os and WMX3 engine does not run in real-time space:

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_ARCHITECTURE\_2\_image0.png](../../illustrations/WMXDOC_FUNC_ARCHITECTURE_2_image0.png)](../../illustrations/WMXDOC_FUNC_ARCHITECTURE_2_image0.png)

WMXDOC\_FUNC\_ARCHITECTURE\_2\_image0.png

[![WMXDOC\_FUNC\_ARCHITECTURE\_2\_image1.png](../../illustrations/WMXDOC_FUNC_ARCHITECTURE_2_image1.png)](../../illustrations/WMXDOC_FUNC_ARCHITECTURE_2_image1.png)

WMXDOC\_FUNC\_ARCHITECTURE\_2\_image1.png

[![WMXDOC\_FUNC\_ARCHITECTURE\_2\_image2.png](../../illustrations/WMXDOC_FUNC_ARCHITECTURE_2_image2.png)](../../illustrations/WMXDOC_FUNC_ARCHITECTURE_2_image2.png)

WMXDOC\_FUNC\_ARCHITECTURE\_2\_image2.png
