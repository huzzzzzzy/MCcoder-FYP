# HSReverseZPulse

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Home Types > HSReverseZPulse
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__h_s_r_z_p.html

## HSReverseZPulse

When the home type is HSReverseZPulse , the axis will search for the home switch in the homing direction. After detecting the home switch, the axis stops and reverses direction to search for the falling edge of the home switch and then the
first Z-pulse after it. The latched Z-pulse position is set as the home position.

The home switch must be placed at a carefully selected position so that the rising edge does not coincide with the Z-pulse. If the rising edge of the home switch and the Z-pulse are at the same position, the same home position might not be
detected every time as the homing routine may detect either that Z-pulse or the next Z-pulse as the home position.

To latch the Z-pulse, the servo must support this feature and the system must be configured to send the signal to latch the Z-pulse and receive the latched position. For additional information, refer to the section explaining the Platform
Module in use.

If the limit switch is found before the home switch, the axis will reverse to find the falling edge of the home switch (see Limit Switches During Homing ).

If the home switch is on at the beginning of homing, the axis will reverse to find the falling edge of the home switch (see Home Switch is Initially On ).

## State Diagram

The following state diagram shows the Home States of this homing procedure.

## State Diagram > Position Diagram

The following position diagram shows an example of the motion of the axis during this homing procedure.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above example motion.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_HOM\_HSRIP\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_HSRIP_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_HSRIP_image0.png)

WMXDOC\_FUNC\_HOM\_HSRIP\_image0.png

[![WMXDOC\_FUNC\_HOM\_HSRIP\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_HSRIP_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_HSRIP_image1.png)

WMXDOC\_FUNC\_HOM\_HSRIP\_image1.png

[![WMXDOC\_FUNC\_HOM\_HSRIP\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_HSRIP_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_HSRIP_image2.png)

WMXDOC\_FUNC\_HOM\_HSRIP\_image2.png
