# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Pitch Error Compensation > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p__p_e__o_v_e_r_v_i_e_w.html

## Overview

Pitch error compensation compensates for physical irregularities along the axis by applying an offset based on the command position of the axis.

Pitch compensation values are defined at the pitch origin and regularly spaced intervals after the pitch origin. At command positions between two pitch points, the offset is calculated by linearly interpolating between the pitch
compensation values of the two points. This is illustrated in the following figure.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_CMP\_PE\_OVERVIEW\_image0.png](../../illustrations/WMXDOC_FUNC_CMP_PE_OVERVIEW_image0.png)](../../illustrations/WMXDOC_FUNC_CMP_PE_OVERVIEW_image0.png)

WMXDOC\_FUNC\_CMP\_PE\_OVERVIEW\_image0.png
