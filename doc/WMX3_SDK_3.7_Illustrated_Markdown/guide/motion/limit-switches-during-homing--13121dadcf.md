# Limit Switches During Homing

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Homing > Overview > Limit Switches During Homing
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__h_o_m__l_s__d_u_r_i_n_g__h_o_m.html

## Limit Switches During Homing

Limit switches (hardware limit, near limit, and external limit) behave differently during homing for the following home types.

HS , HSZPulse , HSReverseZPulse , HSHS , HSTouchProbe , HSOff , HSOffZPulse , HSOffReverseZPulse

The limit switch in the direction of homing will not perform the action specified by the LS Type .

Instead, when the limit switch in the direction of homing is triggered, the axis will reverse and search for the falling edge of the home switch. If the falling edge of the home switch is found before the Max LS Reverse Distance is
traveled, the axis will move an additional Homing Reverse Distance and then start the homing procedure.

## State Diagram

The following state diagram shows the procedure when the limit switch in the direction of homing is triggered for the above home types.

## State Diagram > Position Diagram

The following position diagram shows the movement of the axis when a limit switch is triggered.

## State Diagram > Profile

The following are the velocity and acceleration plots for the above motion.

This procedure will only occur when a limit switch in the direction of homing is triggered. When a limit switch in the direction opposite to the direction of homing is triggered, the limit switch will behave normally.

LSReverseZPulse , LS

The hardware limit switch in the direction of homing is used during the homing procedure. The near and external limit switches in the direction of homing are ignored. All limit switches opposite to the direction of homing behave normally.

NearLSReverseZPulse , NearLS

The near limit switch in the direction of homing is used during the homing procedure. The external limit switch in the direction of homing is ignored. The hardware limit switch in the direction of homing and all limit switches opposite to
the direction of homing behave normally.

ExternalLSReverseZPulse , ExternalLS

The external limit switch in the direction of homing is used during the homing procedure. The near limit switch in the direction of homing is ignored. The hardware limit switch in the direction of homing and all limit switches opposite to
the direction of homing behave normally.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_HOM\_SEC1\_image0.png](../../illustrations/WMXDOC_FUNC_HOM_SEC1_image0.png)](../../illustrations/WMXDOC_FUNC_HOM_SEC1_image0.png)

WMXDOC\_FUNC\_HOM\_SEC1\_image0.png

[![WMXDOC\_FUNC\_HOM\_SEC1\_image1.png](../../illustrations/WMXDOC_FUNC_HOM_SEC1_image1.png)](../../illustrations/WMXDOC_FUNC_HOM_SEC1_image1.png)

WMXDOC\_FUNC\_HOM\_SEC1\_image1.png

[![WMXDOC\_FUNC\_HOM\_SEC1\_image2.png](../../illustrations/WMXDOC_FUNC_HOM_SEC1_image2.png)](../../illustrations/WMXDOC_FUNC_HOM_SEC1_image2.png)

WMXDOC\_FUNC\_HOM\_SEC1\_image2.png
