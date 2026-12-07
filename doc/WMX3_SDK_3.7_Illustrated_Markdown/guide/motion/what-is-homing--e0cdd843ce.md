# What is Homing

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Overview > What is Homing
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__d_e_f_i_n_i_t_i_o_n.html

## What is Homing

A home operation is required to align the axis coordinates to the physical machine. A home operation is typically started by calling the StartHome function.

After a home operation successfully completes, the axis coordinates are shifted so that the position is 0 at the detected home position.

The Home Type parameter determines the homing procedure that is executed during a home operation. The following page contains an explanation of home types.

Home Types

The homing procedure of each home type is explained in detail in separate pages.

The following pages contain tutorials for executing homing using the WMX3 library.

Tutorial 4-1: Homing Tutorial 4-2: Set coordinates Tutorial 4-3: User units Tutorial 4-4: Single turn Tutorial 4-5: Absolute encoders

See the following page for information regarding parameters that affect homing.

Homing Parameters

See the following page for information regarding gantry homing for synchronous gantry axes.

Gantry Homing

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
