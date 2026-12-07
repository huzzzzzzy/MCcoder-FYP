# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > PVT Command > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_v_t__o_v_e_r_v_i_e_w.html

## Overview

The PVT function commands an axis using a sequence of Position-Velocity-Time points. The axis will pass through the specified position at the specified velocity at the specified time. (PVT stands for Position-Velocity-Time.)

PVT functions have the following characteristics:

Along the entire path, the position and velocity of the commanded axis is continuous. Between two points, the acceleration of the commanded axis changes linearly (the jerk is constant). With the StartPVT (Interpolation) function, up to
maxPvtInterpolateAxes axes may be interpolated. The specified axes will start motion in the same communication cycle. The PT, VT, and AT functions allow only the position and time, velocity and time, or acceleration and time to be specified
for each point.

Before a PVT command can be executed, buffer memory for storing point data must be allocated to the commanded axis. When executing the StartPVT (Interpolation) function, buffer memory must be allocated to all commanded axes.

Buffer memory is allocated with the CreatePVTBuffer function. If a PVT motion is started with the StartPVT , StartPVT (Interpolation) , StartPT , StartVT , or StartAT function before allocating buffer memory, a default size buffer memory
(of size maxPvtAppendPoints ) is allocated. However, allocating buffer memory this way is not recommended because there is always a possibility that any memory allocation will fail. For additional information, see Function Calls related
Memory Allocation .

To execute a PVT command containing more than maxPvtAppendPoints points, additional point data must be specified using the optional arguments of the PVT function.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
