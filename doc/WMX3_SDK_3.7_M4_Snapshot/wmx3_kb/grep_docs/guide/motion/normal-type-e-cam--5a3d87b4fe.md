# Normal Type E-CAM

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


TOC: Motion Programming Guideline > Advanced Motion > E-CAM > Normal Type E-CAM
Scope: programming
Manual version: 3.6u1
Source: _w_m_x_d_o_c__f_u_n_c__e_c_m__n_o_r_m_a_l.html

## Normal Type E-CAM

When the E-CAM type is Normal , the slave axis command position is calculated as follows:

If the master axis is exactly at one of the positions in the E-CAM table, the slave axis is commanded the corresponding position. If the master axis is between two positions in the E-CAM table, the slave axis is commanded a position
calculated by linearly interpolating between the two corresponding positions. If the master axis is outside the range of positions in the E-CAM table, the slave axis is commanded the corresponding position of the closest position in the
E-CAM table.

The following example illustrates a typical Normal type E-CAM table:

Master Axis Position | Slave Axis Position
-10000 | 1000
-5000 | 1500
0 | 1000
5000 | 500
10000 | 1000

The above E-CAM table will command the slave axis based on the master axis position as shown in the following plot:
