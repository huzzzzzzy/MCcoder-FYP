# AT Command

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > PVT Command > AT Command
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_v_t__a_t.html

## AT Command

Neither the position or velocity of each point is specified when executing an AT command, but the acceleration is specified instead. The velocity is continuous throughout the entire motion.

## AT Command Example

The following code executes an AT command.

```cpp
Motion::ATCommand at;

at.axis = 0;
at.pointCount = 7;

//Define point data
at.points[0].acc = 0;
at.points[0].timeMilliseconds = 0;

at.points[1].acc = 10000;
at.points[1].timeMilliseconds = 1000;

at.points[2].acc = 10000;
at.points[2].timeMilliseconds = 2000;

at.points[3].acc = -10000;
at.points[3].timeMilliseconds = 3000;

at.points[4].acc = 10000;
at.points[4].timeMilliseconds = 4000;

at.points[5].acc = -10000;
at.points[5].timeMilliseconds = 5000;

at.points[6].acc = -10000;
at.points[6].timeMilliseconds = 6000;

//Start AT motion
wmxlib_CoreMotion->motion->StartAT(&at);
```

The following plots show the position, velocity, and acceleration when the above code is executed.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_PVT\_image4.png](../../illustrations/WMXDOC_FUNC_PVT_image4.png)](../../illustrations/WMXDOC_FUNC_PVT_image4.png)

WMXDOC\_FUNC\_PVT\_image4.png
