# Overview

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Overview
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p__o_v_e_r_v_i_e_w.html

## Overview

Compensation functions of WMX3 can be used to compensate for imperfections in the physical machine which may cause the physical position of an axis to differ from the command and feedback positions of the axis.

Compensation functions will add an offset to the command position of the axis before sending the command to the servo, and subtract the same offset from the feedback position of the axis on the next cycle. This is illustrated in the
following figure.

The compensation offset that is applied depends on the command position of the reference axis (for Pitch Error Compensation and Two-Dimensional Pitch Error Compensation ) or the recent direction of motion of the axis (for Backlash
Compensation ).

The compensation offset does not affect the command position and feedback position values handled by the user. The command position of the axis does not change with the compensation offset. The feedback position of the axis also does not
change with the compensation offset, assuming the servo motor accurately follows the command position .

The compensated command position of the axis equals the command position plus the compensation offset. This status changes with the compensation offset. The compensated feedback position of the axis equals the feedback position plus the
compensation offset (thus, the feedback position equals the compensated feedback position minus the compensation offset). This status also changes with the compensation offset.

The encoder command and encoder feedback statuses contain the command to the servo and the feedback from the servo. These statuses change with the compensation offset.

The total compensation offset and the compensation offset of each type of compensation can be found in the compensation structure obtained by the GetStatus function.

Compensation offsets are only applied to axes operating in Position mode.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_CMP\_OVERVIEW\_image0.png](../../illustrations/WMXDOC_FUNC_CMP_OVERVIEW_image0.png)](../../illustrations/WMXDOC_FUNC_CMP_OVERVIEW_image0.png)

WMXDOC\_FUNC\_CMP\_OVERVIEW\_image0.png
