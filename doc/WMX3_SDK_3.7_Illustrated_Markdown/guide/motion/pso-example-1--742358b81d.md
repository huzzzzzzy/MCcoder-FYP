# PSO Example 1

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Position Synchronous Output (PSO) > PSO Example 1
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_s_o__e_x_a_m_p_l_e1.html

## PSO Example 1

The following example demonstrates a position synchronous output function using the LessThan comparison type.

The parameters are set as follows.

```cpp
ComparisonType = LessThan
Point 0 = 1000
Point 1 = 2000
Point 2 = 3000
```

After setting the above parameters, the axis is moved from position 0 to position 4000 using a position command. The output and active index during this motion are shown in the following figure.

The active index remains 2 during the segment from 3000 to 4000, when the output is inactive. When the comparison yields false for all data points, the active index still contains the index of the data point that last yielded true for the
comparison.

The following is the code for this example.

```cpp
EventControl::ComparatorSource src;
EventControl::PSOOutput out;
double point[3];
Motion::PosCommand pos;

src.axis = 0;
src.sourceType = EventControl::ComparatorSourceType::PosCommand;

out.outputType = EventControl::PSOOutputType::IOOutput;
out.byteAddress = 0;
out.bitAddress = 0;
out.invert = 0;

point[0] = 1000;
point[1] = 2000;
point[2] = 3000;

pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 500;
pos.profile.acc = 500;
pos.profile.dec = 500;
pos.target = 4000;

wmxlib_EventControl->SetPSOConfig(0, EventControl::ComparisonType::LessThan, &src, &out, 0);
wmxlib_EventControl->SetPSOMultipleData(0, 3, point);
wmxlib_EventControl->StartPSO(0);
wmxlib_CoreMotion->motion->StartPos(&pos);
```

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_PSO\_image1.png](../../illustrations/WMXDOC_FUNC_PSO_image1.png)](../../illustrations/WMXDOC_FUNC_PSO_image1.png)

WMXDOC\_FUNC\_PSO\_image1.png
