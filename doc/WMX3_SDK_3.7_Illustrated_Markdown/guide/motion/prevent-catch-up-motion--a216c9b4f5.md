# Prevent Catch Up Motion

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Pitch Error Compensation > Prevent Catch Up Motion
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p__p_e__p_r_e_v_e_n_t__c_a_t_c_h__u_p.html

## Prevent Catch Up Motion

If the Prevent Catch Up Motion parameter is set to true, the initial offset when pitch error compensation is enabled will not cause the axis to move. Instead of executing a catch up motion, the command position is adjusted so that the
compensated command position that is sent to the servo (after applying gear ratio, etc.) does not change.

The following figure shows the change in the command position that occurs when pitch error compensation is enabled when the Prevent Catch Up Motion parameter is set to true.

In the above figure, X is the command position before enabling pitch error compensation, and X' is the command position after enabling pitch error compensation. X' is calculated so that X' plus the offset at X' is equal to X. Therefore, the
compensated command position that is sent to the servo does not change when pitch error compensation is started.

For certain pitch error compensation parameters and axis positions, this function may fail to find a command position that does not move the axis. This typically occurs if the pitch compensation values are unusually large and greater than
the pitch interval. If a valid command position cannot be found, the command position is not changed and catch up motion is executed to apply the initial offset.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_CMP\_PE\_PREVENT\_CATCH\_UP\_image0.png](../../illustrations/WMXDOC_FUNC_CMP_PE_PREVENT_CATCH_UP_image0.png)](../../illustrations/WMXDOC_FUNC_CMP_PE_PREVENT_CATCH_UP_image0.png)

WMXDOC\_FUNC\_CMP\_PE\_PREVENT\_CATCH\_UP\_image0.png
