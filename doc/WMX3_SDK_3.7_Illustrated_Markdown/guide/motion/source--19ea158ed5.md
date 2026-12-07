# Source

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Position Synchronous Output (PSO) > Source
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_s_o__s_o_u_r_c_e.html

## Source

The source of the PSO is specified using the ComparatorSource class.

The ComparatorSource.sourceType can be set to one of the following:

Type | Description
PosCommand | The source is set to the position command ( Pos Cmd ) of an axis.
PosFeedback | The source is set to the position feedback ( Actual Pos ) of an axis.
FollowingError | The source is set to the position command ( Pos Cmd ) minus the position feedback ( Actual Pos ) of an axis.

For axes in Sync state, the Match Pos parameter affects the value of the above sources.

The axis from which the source is obatined is specified with ComparatorSource.axis .

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
