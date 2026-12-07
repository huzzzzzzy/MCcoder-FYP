# Planned Velocity Override Example

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Planned Velocity Override > Planned Velocity Override Example
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_v_o__e_x_a_m_p_l_e1.html

## Planned Velocity Override Example

The following example demonstrates a planned velocity override function using the Equal comparison type.

The parameters are set as follows.

```cpp
ComparisonType = Equal
Point 0 = 10000, Velocity 0 = 5000
Point 1 = 20000, Velocity 1 = 10000
Point 2 = 40000, Velocity 2 = 15000
```

With the above parameters set, the axis is commanded to move from position 0 to position 60000 with a velocity of 2000 (and sufficiently high acceleration and deceleration). The following figure shows the velocity of the axis as it moves
from position 0 to position 60000.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_PVO\_image1.png](../../illustrations/WMXDOC_FUNC_PVO_image1.png)](../../illustrations/WMXDOC_FUNC_PVO_image1.png)

WMXDOC\_FUNC\_PVO\_image1.png
