# PVT Interpolation Command

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > PVT Command > PVT Interpolation Command
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_v_t__i_n_t_p_l.html

## PVT Interpolation Command

PVT interpolation synchronizes the motion of up to maxPvtInterpolateAxes . Each interpolating axis will execute its own PVT point sequence, but they will all start motion in the same communication cycle.

## PVT Interpolation Example

The following code executes a PVT interpolation command.

```cpp
Motion::PVTIntplCommand pvti;

pvti.axisCount = 2;
pvti.axis[0] = 0;
pvti.axis[1] = 1;
pvti.pointCount[0] = 4;
pvti.pointCount[1] = 4;

//Define point data
pvti.points[0][0].pos = 0;
pvti.points[0][0].velocity = 0;
pvti.points[0][0].timeMilliseconds = 0;
pvti.points[1][0].pos = 0;
pvti.points[1][0].velocity = 0;
pvti.points[1][0].timeMilliseconds = 0;

pvti.points[0][1].pos = 5000;
pvti.points[0][1].velocity = 10000;
pvti.points[0][1].timeMilliseconds = 1000;
pvti.points[1][1].pos = 10000;
pvti.points[1][1].velocity = 20000;
pvti.points[1][1].timeMilliseconds = 1000;

pvti.points[0][2].pos = 20000;
pvti.points[0][2].velocity = 20000;
pvti.points[0][2].timeMilliseconds = 2000;
pvti.points[1][2].pos = 25000;
pvti.points[1][2].velocity = 10000;
pvti.points[1][2].timeMilliseconds = 2000;

pvti.points[0][3].pos = 30000;
pvti.points[0][3].velocity = 0;
pvti.points[0][3].timeMilliseconds = 3000;
pvti.points[1][3].pos = 30000;
pvti.points[1][3].velocity = 0;
pvti.points[1][3].timeMilliseconds = 3000;

//Start PVT interpolation motion
wmxlib_CoreMotion->motion->StartPVT(&pvti);
```

The following plots show the position, velocity, and acceleration when the above code is executed.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_PVT\_image1.png](../../illustrations/WMXDOC_FUNC_PVT_image1.png)](../../illustrations/WMXDOC_FUNC_PVT_image1.png)

WMXDOC\_FUNC\_PVT\_image1.png
