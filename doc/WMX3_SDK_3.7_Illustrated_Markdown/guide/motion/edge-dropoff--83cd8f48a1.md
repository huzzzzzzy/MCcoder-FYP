# Edge Dropoff

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Two-Dimensional (2D) Pitch Error Compensation > Edge Dropoff
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p_2_d_p_e__e_d_g_e__d_r_o_p_o_f_f.html

## Edge Dropoff

The Edge Dropoff Distance specifies the distance beyond the area where pitch points are defined over which the offset reduces to 0. This distance is defined separately for each reference axis.

An example of the offsets when the Edge Dropoff Distance is set to 2000 for both reference axes is shown below. The area where pitch points are defined is 0 to 2000 for both reference axes.

If the Edge Dropoff Distance is set to 0, the offsets will not reduce to 0 at the edges.

An example of the offsets when the Edge Dropoff Distance is set to 0 for both reference axes is shown below. The same pitch points as the above example are used.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_CMP\_2DPE\_EDGE\_DROPOFF\_image0.png](../../illustrations/WMXDOC_FUNC_CMP_2DPE_EDGE_DROPOFF_image0.png)](../../illustrations/WMXDOC_FUNC_CMP_2DPE_EDGE_DROPOFF_image0.png)

WMXDOC\_FUNC\_CMP\_2DPE\_EDGE\_DROPOFF\_image0.png

[![WMXDOC\_FUNC\_CMP\_2DPE\_EDGE\_DROPOFF\_image1.png](../../illustrations/WMXDOC_FUNC_CMP_2DPE_EDGE_DROPOFF_image1.png)](../../illustrations/WMXDOC_FUNC_CMP_2DPE_EDGE_DROPOFF_image1.png)

WMXDOC\_FUNC\_CMP\_2DPE\_EDGE\_DROPOFF\_image1.png
