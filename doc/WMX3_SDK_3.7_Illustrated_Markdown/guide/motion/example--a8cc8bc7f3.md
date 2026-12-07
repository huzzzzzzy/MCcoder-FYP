# Example

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Two-Dimensional (2D) Pitch Error Compensation > Example
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p_2_d_p_e__e_x_a_m_p_l_e.html

## Example

In this example, the two-dimensional pitch error compensation parameters are set as follows.

```cpp
Pitch Origin Position[0] = 0
Pitch Origin Position[1] = 0
Pitch Origin Index[0] = 2
Pitch Origin Index[1] = 2
Pitch Interval[0] = 10000
Pitch Interval[1] = 10000
Pitch Count[0] = 5
Pitch Count[1] = 5
```

Pitch compensation values are listed in the following table.

Y[0] | Y[1] | Y[2] | Y[3] | Y[4]
X[0] | 1 | 2 | 3 | 4 | 5
X[1] | 3 | 4 | 5 | 6 | 7
X[2] | 5 | 6 | 7 | 8 | 9
X[3] | 7 | 8 | 9 | 10 | 11
X[4] | 9 | 10 | 11 | 12 | 13

In this example, the pitch origin is at position (0, 0), and corresponds to index (2, 2) of the pitch compensation value array. The pitch interval is 10000 for both reference axes, so the pitch points will be defined at each combination of
positions -20000, -10000, 0, 10000, and 20000 for the two reference axes.

The following plot shows the offset at each command position.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_CMP\_2DPE\_image0.png](../../illustrations/WMXDOC_FUNC_CMP_2DPE_image0.png)](../../illustrations/WMXDOC_FUNC_CMP_2DPE_image0.png)

WMXDOC\_FUNC\_CMP\_2DPE\_image0.png
