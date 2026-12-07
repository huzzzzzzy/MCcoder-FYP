# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Advanced Motion > Spline > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__s_p_l__o_v_e_r_v_i_e_w.html

## Overview

The spline function moves two to six axes along a path that is defined by a point sequence and other parameters.

Spline functions have the following characteristics:

Along the entire path, the position, velocity, and acceleration of the commanded axes are continuous. Up to six axes may be commanded. Two types of splines are supported: cubic splines, which passes through every point in the point
sequence, and cubic basis splines, which approach but might not pass through the specified points. Four methods for generating the velocity and acceleration profile along the spline are supported: Total Time Spline : The total time to
execute the entire spline motion is specified. Point Time Spline : The time at which each point is passed is specified. Profile Spline : The profile along the spline is specified using the Profile class. Velocity Acceleration Limited Spline
: The velocity and acceleration limits of each commanded axis is specified, and a profile that executes the spline motion as fast as possible while staying within those axis limits is generated. The size of the buffer memory for storing the
point data can be specified by the user. With a sufficiently large buffer size, splines containing hundreds of thousands or millions of points can be executed.

Spline commands are executed by channel. There are maxSplineChannel channels available for executing spline commands. Each channel can independently execute a spline command.

Before a spline command can be executed by a spline channel, a buffer memory for storing point data must be allocated for that channel. The CreateSplineBuffer function is used to allocate the buffer memory. This function only needs to be
called once after starting the engine. This function may fail if contiguous memory of the specified size could not be obtained from the system. For deterministic behavior, this function should be called during the initialization of the user
application, and not immediately before using the spline channel. For additional information, see Function Calls related Memory Allocation .

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
