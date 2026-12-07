# Override in Opposite Direction

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Override Motion > Override in Opposite Direction
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__o_v_r_d__o_p_p_o_s_i_t_e__d_i_r.html

## Override in Opposite Direction

If the target position of the override is in the opposite direction of the axis motion, the axis will either decelerate to a stop or the command velocity will be immediately set to 0 depending on the Prohibit Overtravel parameter.

## Disabled Type

If the prohibit overtravel parameter is set to Disabled , the axis will decelerate to a stop at the specified deceleration, and then move to the target position.

The following plots show the position, velocity, and acceleration whne the prohibit overtravel parameter is set to Disabled and the target position of the override is in the opposite direction.

## Disabled Type > ChangeDeceleration and ChangeInitialVelocity Types

If the prohibit overtravel parameter is set to ChangeDeceleration or ChangeInitialVelocity , the command velocity will be set to zero immediately to prevent overtravel .

The following plots show the position, velocity, and acceleration when the prohibit overtravel parameter is set to ChangeDeceleration or ChangeInitialVelocity and the target position of the override is in the opposite direction.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_OVRD\_image7.png](../../illustrations/WMXDOC_FUNC_OVRD_image7.png)](../../illustrations/WMXDOC_FUNC_OVRD_image7.png)

WMXDOC\_FUNC\_OVRD\_image7.png

[![WMXDOC\_FUNC\_OVRD\_image8.png](../../illustrations/WMXDOC_FUNC_OVRD_image8.png)](../../illustrations/WMXDOC_FUNC_OVRD_image8.png)

WMXDOC\_FUNC\_OVRD\_image8.png
