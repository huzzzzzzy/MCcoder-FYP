# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Planned Velocity Override > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_v_o__o_v_e_r_v_i_e_w.html

## Overview

Planned velocity override functions are used to override the velocity of an axis that is currently performing a position command when a particular condition is satisfied.

A planned velocity override channel consists of four components: the source, the comparator, the data points, and the output. The relation between these components is expressed in the following diagram:

The source is compared against one or more data points using the comparator. If any of the comparisons yield true, the output is enabled (the velocity of the override axis is overridden). Otherwise, the output is disabled (the velocity of
the override axis is unchanged).

If the comparison yields true, the index of the data point that causes the comparison to yield true becomes the active index and the override velocity associated with that data point becomes the active velocity. If multiple data points
cause the comparison to yield true, the data point with the smallest position becomes the active index.

If the override axis is not performing a position command when the condition is satisfied, nothing happens.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_PVO\_image0.png](../../illustrations/WMXDOC_FUNC_PVO_image0.png)](../../illustrations/WMXDOC_FUNC_PVO_image0.png)

WMXDOC\_FUNC\_PVO\_image0.png
