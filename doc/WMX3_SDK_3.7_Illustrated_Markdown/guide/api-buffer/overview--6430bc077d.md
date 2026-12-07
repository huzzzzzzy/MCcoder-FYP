# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > API Buffer > Blending Motion > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__a_p_b__b_l_e_n_d_i_n_g__s_e_c0.html

## Overview

This section discusses how to use the API buffer function with blending type linear and circular interpolation overrides to execute smooth motion along a path defined by a sequence of linear and circular interpolations.

To execute the motion described in this section, the Linear Intpl Override Type parameter of all interpolating axes must be set to FastBlending or Blending and the Circular Intpl Override Type parameter of all interpolating axes must be set
to FastBlending or Blending .

The advantages of this method of executing motion are:

The motion is flexible. Any API function can be appended to the API buffer in between linear and circular interpolation calls. An example that involves events is discussed later in this section. Because the motion only involves linear and
circular interpolations, any number of axes may be included in the motion. The smoothing curve between the linear and circular interpolations is a "blending" type curve. The API buffer can be set to any size. With a large buffer, a large
number of linear and circular interpolations may be queued in the buffer at once. Linear and circular interpolations can be appended to the API buffer dynamically as it executes. The length of the motion is unlimited.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
