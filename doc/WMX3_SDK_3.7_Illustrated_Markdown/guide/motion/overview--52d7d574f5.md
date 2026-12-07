# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Backlash Compensation > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p__b_l__o_v_e_r_v_i_e_w.html

## Overview

Backlash compensation will apply an offset when the direction of motion is changed. This compensates for imperfections in the machine which cause the axis to not move immediately after changing direction. Parameters determine whether the
backlash offset is applied immediately upon changing direction, or if it is applied more gradually over a short distance after changing direction. Distance Low , Distance High , Backlash Low , and Backlash High are parameters for backlash
compensation.

The following diagram shows the offsets applied at various distances after changing direction:

This diagram assumes that the axis has been traveling in the negative direction, after which positive backlash compensation has been enabled. An offset will be applied the next time the axis changes direction and starts to travel in the
positive direction.

The reference position in the diagram corresponds to the position at which the axis changes direction from the negative direction to the positive direction. The reference position changes with the movement of the axis. Whenever the axis
position is less than the reference position, the reference position will change to equal the axis position. Whenever the axis position is greater than the reference position plus Distance High plus Distance Low , the reference position
will change to equal the axis position minus Distance High minus Distance Low .

The factors that affect the offset amount are the distance moved relative to the reference position, and whether the axis is currently moving in the positive direction (represented by the blue line in the above diagram) or in the negative
direction (represented by the red line in the above diagram). As can be seen from the above diagram, the offset amount is larger while moving in the positive direction, and changing direction from positive to negative will suddenly reduce
the offset amount by Backlash Low .

For example, consider an axis that has been traveling in the negative direction for a relatively long distance (a distance longer than the sum of Distance High and Distance Low ). The axis then reverses direction and starts moving in the
positive direction. Immediately after changing direction from negative to positive, an offset equal to Backlash Low is applied, as indicated by the blue line. As the axis continues to move in the positive direction, the offset will start to
increase after passing Distance Low , peaking at an offset of Backlash High after passing Distance High . After the axis travels a distance equal to the sum of Distance High and Distance Low , the reference position starts to shift so that
it is equal to the axis position minus Distance High minus Distance Low .

At this point, the axis reverses direction and starts to move in the negative direction. The offset immediately changes from Backlash High to Backlash High minus Backlash Low , as indicated by the red line. As the axis continues to move in
the negative direction, the offset will start to decrease after traveling a distance equal to Distance Low (the axis is at Distance High from the reference position), and reduces to an offset of 0 after traveling a distance equal to
Distance High (the axis is at Distance Low from the reference position). After the axis travels a distance equal to the sum of Distance High and Distance Low (the axis is at the reference position), the reference position starts to shift so
that it is equal to the axis position.

When the axis changes direction, the offset will immediately change from the value indicated by the blue line to the value indicated by the red line, or the opposite.

The above discussion assumed that positive backlash compensation has been enabled. Negative backlash compensation assumes that the axis has been traveling in the positive direction before backlash compensation is enabled, and is illustrated
by the following diagram:

The offset is always positive or zero with positive backlash compensation, and always negative or zero with negative backlash compensation. The reference position when negative backlash compensation is initially enabled is on the right side
of the diagram, and compensation is applied when the axis position is in the negative direction of this reference position. Whenever the axis position is greater than the reference position, the reference position will change to equal the
axis position. Whenever the axis position is less than the reference position minus Distance High minus Distance Low , the reference position will change to equal the axis position plus Distance High minus Distance Low .

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_CMP\_BL\_image0.png](../../illustrations/WMXDOC_FUNC_CMP_BL_image0.png)](../../illustrations/WMXDOC_FUNC_CMP_BL_image0.png)

WMXDOC\_FUNC\_CMP\_BL\_image0.png

[![WMXDOC\_FUNC\_CMP\_BL\_image1.png](../../illustrations/WMXDOC_FUNC_CMP_BL_image1.png)](../../illustrations/WMXDOC_FUNC_CMP_BL_image1.png)

WMXDOC\_FUNC\_CMP\_BL\_image1.png
