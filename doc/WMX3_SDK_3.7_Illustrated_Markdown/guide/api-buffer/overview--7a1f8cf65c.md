# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Buffer > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__o_v_e_r_v_i_e_w.html

## Overview

The API buffer can store most API function calls from the WMX3 library and execute them sequentially in a nearly deterministic manner.

If API functions are called directly from a Windows application, there may be slight to moderate delays in the execution timing because Windows is not a real time operating system (these delays can be avoided by developing applications that
run under the RTX operating system: Support for user application development running only on a real-time OS ). By storing API function calls beforehand in the API buffer, these delays can be avoided and API functions executed sequentially
at timings that are precise to the communication cycle.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
