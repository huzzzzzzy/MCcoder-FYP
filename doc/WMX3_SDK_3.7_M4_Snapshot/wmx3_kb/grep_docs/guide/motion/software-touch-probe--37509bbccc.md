# Software Touch Probe

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Other Functions > Touch Probe > Software Touch Probe
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__t_p_r__s_w.html

## Software Touch Probe

The software touch probe function stores the position of an axis when an input signal is set. The precision of the latched position depends on the communication period, and is usually lower than the precision of hardware touch probes.

The following example shows the difference between each "logic" and "mode" option when using software touch probes. "Read Touch Probe Data" refers to the timing that the latched position is read using the GetSoftwareTouchProbeCounterValue
function.
