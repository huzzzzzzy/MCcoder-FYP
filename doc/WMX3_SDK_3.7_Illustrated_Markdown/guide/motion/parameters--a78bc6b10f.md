# Parameters

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


TOC: Motion Programming Guideline > Other Functions > Compensation > Two-Dimensional (2D) Pitch Error Compensation > Parameters
Scope: programming
Source: _w_m_x_d_o_c__f_u_n_c__c_m_p_2_d_p_e__p_a_r_a_m_e_t_e_r.html

## Parameters

Two-dimensional pitch error compensation parameters are specified using the TwoDPitchErrorCompensationData class.

Parameter | Description
Axis | The compensation axis to which the offset is applied.
Reference Axis [2] | The two reference axes that determine the offset amount. Either reference axis may be the same as the compensation axis, or the compensation and two reference axes may all be different axes.
Pitch Origin Position [2] | The command positions of the two reference axes at the pitch origin, in user units. These values are specified as absolute positions unless the originPositionType option is changed to Relative .
Pitch Origin Index [2] | The indices of the pitch origin for the two reference axes. Each value is an integer between 0 and Pitch Count - 1. These values determine which pair of indices of the Pitch Compensation Value two-dimensional array
corresponds to the pitch origin. For example, if pitchOrigin[0] = 2 and pitchOrigin[1] = 3, then the array element corresponding to the pitch origin is pitchCompensationValue[2][3].
Pitch Interval [2] | The distance between pitch points for each of the two reference axes, in user units.
Pitch Interval Direction [2] | For each of the two reference axes, if this value is set to 0 or 1, the values in the Pitch Compensation Value array are specified normally. If this value is set to -1, the values in the Pitch Compensation
Value array are specified in reverse order. See the description for the Pitch Compensation Value .
Pitch Count [2] | The number of pitch points for each of the two reference axes. These values must be between 1 and max2dPitchErrorCompPoints .
Pitch Compensation Value [ max2dPitchErrorCompPoints ] [ max2dPitchErrorCompPoints ] | A two-dimensional array containing the offset at each pitch point, in user units. The first index of the array corresponds to the first reference axis
and the second index of the array corresponds to the second reference axis. Offsets are specified in the elements of the array with the first index between 0 and the Pitch Count -1 of the first reference axis and the second index between 0
and the Pitch Count -1 of the second reference axis. For each reference axis, offsets are specified in the indices in ascending order of the pitch point positions. For each reference axis, if the Pitch Interval Direction is set to -1,
offsets are specified in the indices in descending order of the pitch point positions. The offset at the pitch origin is specified in the element with the first index equal to the Pitch Origin Index of the first reference axis and the
second index equal to the Pitch Origin Index of the second reference axis.
Edge Dropoff Distance [2] | The distance beyond the first and last pitch points at which the offset reduces to 0, in user units, for the two reference axes. If this parameter is set to 0, the offset will not reduce to 0 at command positions
beyond the first and last pitch points for that reference axis. Also see Edge Dropoff .

## Free Position Mode Parameters

In Free Position Mode , two-dimensional pitch error compensation parameters are specified using the TwoDPitchErrorCompensationFreePositionData class.

Parameter | Description
Axis | The compensation axis to which the offset is applied.
Reference Axis [2] | The two reference axes that determine the offset amount. Either reference axis may be the same as the compensation axis, or the compensation and two reference axes may all be different axes.
Pitch Position [2] [ max2dPitchErrorCompPoints ] | A two-dimensional array containing the position of each pitch point, in user units. The first index of the array specifies the reference axis (0 for the first reference axis and 1 for the
second reference axis) and the second index of the array specifies the pitch point. Pitch positions must be specified in ascending order.
Pitch Count [2] | The number of pitch points for each of the two reference axes. These values must be between 2 and max2dPitchErrorCompPoints .
Pitch Compensation Value [ max2dPitchErrorCompPoints ] [ max2dPitchErrorCompPoints ] | A two-dimensional array containing the offset at each pitch point, in user units. The first index of the array corresponds to the first reference axis
and the second index of the array corresponds to the second reference axis. Offsets are specified in the elements of the array with the first index between 0 and the Pitch Count -1 of the first reference axis and the second index between 0
and the Pitch Count -1 of the second reference axis. Each value corresponds to the Pitch Position at the same index.
Edge Dropoff Distance [2] | The distance beyond the first and last pitch points at which the offset reduces to 0, in user units, for the two reference axes. If this parameter is set to 0, the offset will not reduce to 0 at command positions
beyond the first and last pitch points for that reference axis. Also see Edge Dropoff .

## Illustrations from the 3.6u1 source manual

[![doxygen.png](../../illustrations/doxygen.png)](../../illustrations/doxygen.png)

doxygen.png
