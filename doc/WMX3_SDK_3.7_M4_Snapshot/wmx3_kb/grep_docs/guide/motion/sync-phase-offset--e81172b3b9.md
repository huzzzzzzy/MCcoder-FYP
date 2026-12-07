# Sync Phase Offset

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Basic Motion > Synchronization > Sync Phase Offset
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__s_y_n__p_h_a_s_e__o_f_f_s_e_t.html

## Sync Phase Offset

Sync phase offsets can be added to the slave axis position during sync control. The sync phase offset is an additional position offset that is added to the slave axis but not the master axis.

When a sync phase offset is applied, a catch up motion is executed to apply the offset. The sync phase offset may be applied while the master and slave axes are in motion.

The following plots show the positions and velocities of a pair of axes to which two different sync phase offsets are applied at different timings.

Sync phase offsets may be applied as absolute or relative values. The current absolute sync phase offset can be checked with the Sync Phase Offset status of the slave axis.
