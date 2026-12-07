# Sync Phase Offset

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Basic Motion > Synchronization > Sync Phase Offset
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__s_y_n__p_h_a_s_e__o_f_f_s_e_t.html

## Sync Phase Offset

Sync phase offsets can be added to the slave axis position during sync control. The sync phase offset is an additional position offset that is added to the slave axis but not the master axis.

When a sync phase offset is applied, a catch up motion is executed to apply the offset. The sync phase offset may be applied while the master and slave axes are in motion.

The following plots show the positions and velocities of a pair of axes to which two different sync phase offsets are applied at different timings.

Sync phase offsets may be applied as absolute or relative values. The current absolute sync phase offset can be checked with the Sync Phase Offset status of the slave axis.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png

[![WMXDOC\_FUNC\_SYN\_SEC4\_image0.png](../../illustrations/WMXDOC_FUNC_SYN_SEC4_image0.png)](../../illustrations/WMXDOC_FUNC_SYN_SEC4_image0.png)

WMXDOC\_FUNC\_SYN\_SEC4\_image0.png
