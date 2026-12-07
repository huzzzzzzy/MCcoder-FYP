# Interpolation Overrides

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Interpolation > Interpolation Overrides
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__i_n_t__o_v_e_r_r_i_d_e.html

## Interpolation Overrides

When a linear or circular interpolation command is executed while one or more of the commanded axes are already executing a linear or circular interpolation command, the new interpolation command is executed as an override command. During
an interpolation override, a transition segment is generated between the original and override interpolations to prevent sudden changes in the velocities of any of the interpolating axes. Interpolations cannot be overridden again during the
transition segment (the Detail Op State status will be set to Intpl_OverrideSetup or Intpl_OverrideSmoothing during the transition segment).

There are three override types for linear interpolation.

FastBlending Blending Smoothing

The linear interpolation override type is set using the Linear Intpl Override Type parameter. The default linear interpolation override type is FastBlending . This is the recommended linear interpolation override type.

There are two override types for circular interpolation.

FastBlending Blending

The circular interpolation override type is set using the Circular Intpl Override Type parameter. The default circular interpolation override type is FastBlending . This is the recommended circular interpolation override type.

A limitation of the FastBlending is that if only a part of the axes of an interpolation command is overridden, the remaining axes will decelerate to a stop. For example, if axes 0, 1, and 2 are executing a linear interpolation command and
axes 1 and 2 are overridden with a circular interpolation command, then axis 0 will decelerate to a stop.

When executing interpolation overrides, relative interpolation commands ( StartLinearIntplMov and StartCircularIntplMov ) will be relative to the target position of the interpolation that is being overridden.

Another use of linear interpolation overrides is blending motion using the API buffer (see Blending Motion ).

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
