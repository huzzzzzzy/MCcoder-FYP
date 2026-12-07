# Setting the Center of Rotation

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Advanced Motion > Path Interpolation with Rotation > Setting the Center of Rotation
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__p_t_r__c_e_n_t_e_r__r_o_t_a_t_i_o_n.html

## Setting the Center of Rotation

While executing a path interpolation with rotation, whenever there is a curve or corner in the path, the rotational axis will move an amount equal to the change in direction. When this occurs, the X and Y axes also move as if the entire
path has been rotated around the center of rotation of the path.

The coordinates for the center of rotation can be obtained using the same methods as obtaining the segment coordinates.

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
