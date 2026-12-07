# Duration and Option

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Position Synchronous Output (PSO) > Duration and Option
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_s_o__o_p_t_i_o_n.html

## Duration and Option

The minimum duration is set with an argument to the SetPSOConfig function. When the PSO comparison yields true and the output is set, the output will be held for the specified duration after the PSO comparison no longer yields true. For
example, if the minimum duration is set to 2000 and the comparison type is Equal , the output will be set to 1 for 2 seconds after the source passes through a data point. After this duration, the output will be set to 0. If the source
passes through another data point before this duration elapses, the duration is reset back to 2 seconds.

If the minimum duration is set to 0, the output will be set to 1 only on the cycles that the PSO comparison yields true. The output will be set to 0 on the other cycles.

Other options are specified with the PSOOption class. The options that can be specified with this class are as follows.

allowTriggerOnStart

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
