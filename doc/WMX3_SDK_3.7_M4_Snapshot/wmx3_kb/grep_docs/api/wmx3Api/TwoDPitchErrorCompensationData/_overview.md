# wmx3Api::TwoDPitchErrorCompensationData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::TwoDPitchErrorCompensationData
- TwoDPitchErrorCompensationData
- enable
- axis
- referenceAxis
- pitchOriginPosition
- pitchOriginIndex
- pitchInterval
- pitchIntervalDirection
- pitchCount
- pitchCompensationValue
- edgeDropoffDistance
- options

Source pages:
- classwmx3_api_1_1_two_d_pitch_error_compensation_data.html
- classwmx3_api_1_1_two_d_pitch_error_compensation_data.html

Qualified members:
- wmx3Api::TwoDPitchErrorCompensationData::enable :: int enable
- wmx3Api::TwoDPitchErrorCompensationData::axis :: int axis
- wmx3Api::TwoDPitchErrorCompensationData::options :: PitchErrorCompensationOptions options

## Overview

This class contains data for two-dimensional pitch error compensation. Also see Parameters .

## Data members

Data member: int enable
Description: If 1, two-dimensional pitch error compensation is enabled. If 0, two-dimensional pitch error compensation is disabled.

Data member: int axis
Description: The compensation axis to which the offset is applied.

Data member: int referenceAxis [2]
Description: The two reference axes that determine the offset amount.

Data member: double pitchOriginPosition [2]
Description: The command positions of the two reference axes at the pitch origin, in user units.

Data member: int pitchOriginIndex [2]
Description: The indices of the pitch origin for the two reference axes.

Data member: double pitchInterval [2]
Description: The distance between pitch points for each of the two reference axes, in user units.

Data member: char pitchIntervalDirection [2]
Description: For each of the two reference axes, if this value is set to 0 or 1, the values in the pitchCompensationValue array are specified normally. If this value is set to -1, the values in the pitchCompensationValue array are specified
in reverse order.

Data member: int pitchCount [2]
Description: The number of pitch points for each of the two reference axes. These values must be between 1 and max2dPitchErrorCompPoints .

Data member: double pitchCompensationValue [ constants::max2dPitchErrorCompPoints ][ constants::max2dPitchErrorCompPoints ]
Description: A two-dimensional array containing the offset at each pitch point, in user units. The first index of the array corresponds to the first reference axis and the second index of the array corresponds to the second reference axis.

Data member: double edgeDropoffDistance [2]
Description: The distance beyond the first and last pitch points at which the offset reduces to 0, in user units, for the two reference axes. If this parameter is set to 0, the offset will not reduce to 0 at command positions beyond the
first and last pitch points for that reference axis.

Data member: PitchErrorCompensationOptions options
Description: The pitch error compensation options.
