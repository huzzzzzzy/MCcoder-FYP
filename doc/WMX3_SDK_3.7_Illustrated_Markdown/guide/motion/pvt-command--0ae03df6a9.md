# PVT Command

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > PVT Command > PVT Command
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_v_t__p_v_t.html

## PVT Command

PVT commands execute a sequence of Position-Velocity-Time points.

## PVT Command Example

The following code executes a simple PVT command consisting of four points.

```cpp
Motion::PVTCommand pvt;

pvt.axis = 0;
pvt.pointCount = 5;

//Define point data
pvt.points[0].pos = 0;
pvt.points[0].velocity = 0;
pvt.points[0].timeMilliseconds = 0;

pvt.points[1].pos = 5500;
pvt.points[1].velocity = 10000;
pvt.points[1].timeMilliseconds = 1000;

pvt.points[2].pos = 20500;
pvt.points[2].velocity = 20000;
pvt.points[2].timeMilliseconds = 2000;

pvt.points[3].pos = 45000;
pvt.points[3].velocity = 30000;
pvt.points[3].timeMilliseconds = 3000;

pvt.points[4].pos = 60000;
pvt.points[4].velocity = 0;
pvt.points[4].timeMilliseconds = 4000;

//Start PVT motion
wmxlib_CoreMotion->motion->StartPVT(&pvt);
```

The following plots show the position, velocity, and acceleration when the above code is executed.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_PVT\_image0.png](../../illustrations/WMXDOC_FUNC_PVT_image0.png)](../../illustrations/WMXDOC_FUNC_PVT_image0.png)

WMXDOC\_FUNC\_PVT\_image0.png
