# Software Touch Probe

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Touch Probe > Software Touch Probe
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__t_p_r__s_w.html

## Software Touch Probe

The software touch probe function stores the position of an axis when an input signal is set. The precision of the latched position depends on the communication period, and is usually lower than the precision of hardware touch probes.

The following example shows the difference between each "logic" and "mode" option when using software touch probes. "Read Touch Probe Data" refers to the timing that the latched position is read using the GetSoftwareTouchProbeCounterValue
function.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_TPR\_image0.png](../../illustrations/WMXDOC_FUNC_TPR_image0.png)](../../illustrations/WMXDOC_FUNC_TPR_image0.png)

WMXDOC\_FUNC\_TPR\_image0.png
