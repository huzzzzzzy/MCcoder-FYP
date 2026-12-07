# Home Shift

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Overview > Home Shift
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__h_o_m_e__s_h_i_f_t.html

## Home Shift

After the home position is found, the axis will usually be in motion and must decelerate to a stop. After decelerating to a stop, the axis will move to the home position. The velocity, acceleration, and deceleration during this motion are
specified with the Home Shift Velocity , Home Shift Acc , and Home Shift Dec parameters.

If the Home Shift Distance is nonzero, the home position will be shifted in the Home Direction (if Home Shift Distance is positive) or in the reverse direction (if Home Shift Distance is negative). After stopping, the axis will move to the
shifted home position instead.

## Home Shift Distance is Zero

The following position diagram shows an example of the motion of the axis during homing using the ZPulse home type.

The following are the velocity and acceleration plots for the above motion.

## Home Shift Distance is Zero > Home Shift Distance is Positive

The following position diagram shows an example of the motion of the axis during homing with a positive Home Shift Distance .

The following are the velocity and acceleration plots for the above motion.

## Home Shift Distance is Zero > Home Shift Distance is Negative

The following position diagram shows an example of the motion of the axis during homing with a negative Home Shift Distance .

The following are the velocity and acceleration plots for the above motion.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image0.png)

WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image0.png

[![WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image1.png)

WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image1.png

[![WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image2.png)

WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image2.png

[![WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image3.png](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image3.png)](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image3.png)

WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image3.png

[![WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image4.png](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image4.png)](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image4.png)

WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image4.png

[![WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image5.png](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image5.png)](../../illustrations/WMXDOC_FUNC_HOM_HOME_SHIFT_image5.png)

WMXDOC\_FUNC\_HOM\_HOME\_SHIFT\_image5.png
