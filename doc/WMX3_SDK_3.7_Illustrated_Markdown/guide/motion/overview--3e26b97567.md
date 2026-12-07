# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Two-Dimensional (2D) Pitch Error Compensation > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p_2_d_p_e__o_v_e_r_v_i_e_w.html

## Overview

Two-Dimensional (2D) pitch error compensation is similar to pitch error compensation, except two reference axes and a compensation axis are specified. The offset is determined from the positions of the two reference axes, and applied to the
compensation axis. The compensation axis can be the same axis as one of the reference axis or a different axis.

The offset values are specified in a two-dimensional array, with each dimension of the array corresponding to one of the two reference axes. The total number of offset values that must be defined is equal to the product of the pitch count
of the first reference axis and the pitch count of the second reference axis. The following figure shows the offsets of two-dimensional pitch error compensation.

At any pair of positions for the first and second reference axes, the offset is calculated by taking the weighted average of the surrounding four points. This is illustrated in the following figure.

Two-dimensional pitch error compensation is operated in channels. Each channel operates independently of other channels, and channels may share the same compensation axis or reference axes. Up to max2dPitchErrorCompChannel channels can be
operated at the same time.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_CMP\_2DPE\_OVERVIEW\_image0.png](../../illustrations/WMXDOC_FUNC_CMP_2DPE_OVERVIEW_image0.png)](../../illustrations/WMXDOC_FUNC_CMP_2DPE_OVERVIEW_image0.png)

WMXDOC\_FUNC\_CMP\_2DPE\_OVERVIEW\_image0.png

[![WMXDOC\_FUNC\_CMP\_2DPE\_OVERVIEW\_image1.png](../../illustrations/WMXDOC_FUNC_CMP_2DPE_OVERVIEW_image1.png)](../../illustrations/WMXDOC_FUNC_CMP_2DPE_OVERVIEW_image1.png)

WMXDOC\_FUNC\_CMP\_2DPE\_OVERVIEW\_image1.png
