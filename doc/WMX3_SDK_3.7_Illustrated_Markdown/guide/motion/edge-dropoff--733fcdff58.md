# Edge Dropoff

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Pitch Error Compensation > Edge Dropoff
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p__p_e__e_d_g_e__d_r_o_p_o_f_f.html

## Edge Dropoff

The Edge Dropoff Distance specifies the distance beyond the first and last pitch points over which the offset reduces to 0. The offset gradually decreases to 0 over this distance in the negative direction of the first pitch point and the
postive direction of the last pitch point.

An example of the offsets when the Edge Dropoff Distance is set to 2000 is shown below. The first pitch point is at position 0 and the last pitch point is at position 3000.

If the Edge Dropoff Distance is set to 0, the offsets will not reduce to 0 at the edges.

An example of the offsets when the Edge Dropoff Distance is set to 0 is shown below. The same pitch points as the above example are used.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_CMP\_PE\_image3.png](../../illustrations/WMXDOC_FUNC_CMP_PE_image3.png)](../../illustrations/WMXDOC_FUNC_CMP_PE_image3.png)

WMXDOC\_FUNC\_CMP\_PE\_image3.png

[![WMXDOC\_FUNC\_CMP\_PE\_image4.png](../../illustrations/WMXDOC_FUNC_CMP_PE_image4.png)](../../illustrations/WMXDOC_FUNC_CMP_PE_image4.png)

WMXDOC\_FUNC\_CMP\_PE\_image4.png
