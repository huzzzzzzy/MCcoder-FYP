# Acceleration Reset

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Override Motion > Acceleration Reset
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__o_v_r_d__a_c_c.html

## Acceleration Reset

If an override motion command is executed while the axis is accelerating or decelerating, the acceleration will be reset to 0 for most profile types.

The following plots show the position, velocity, and acceleration when the override is executed while the axis is accelerating. The profile type is SCurve .

## Acceleration for TrapezoidalMAT Profile

The TrapezoidalMAT profile type preserves the acceleration when an override is executed. The following plots show the position, velocity, and acceleration when an override is executed with the TrapezoidalMAT profile type. The moving average
time is set to 1 second.

The TrapezoidalMAT profile type should be used if an override may occur while the axis is accelerating or decelerating, and a large jerk is undesirable.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_OVRD\_image2.png](../../illustrations/WMXDOC_FUNC_OVRD_image2.png)](../../illustrations/WMXDOC_FUNC_OVRD_image2.png)

WMXDOC\_FUNC\_OVRD\_image2.png

[![WMXDOC\_FUNC\_OVRD\_image3.png](../../illustrations/WMXDOC_FUNC_OVRD_image3.png)](../../illustrations/WMXDOC_FUNC_OVRD_image3.png)

WMXDOC\_FUNC\_OVRD\_image3.png
