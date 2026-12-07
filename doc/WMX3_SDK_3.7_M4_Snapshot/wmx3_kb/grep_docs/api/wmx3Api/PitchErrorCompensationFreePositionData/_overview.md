# wmx3Api::PitchErrorCompensationFreePositionData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::PitchErrorCompensationFreePositionData
- PitchErrorCompensationFreePositionData
- enable
- pitchPosition
- pitchCount
- pitchCompensationValue
- edgeDropoffDistance
- options

Source pages:
- classwmx3_api_1_1_pitch_error_compensation_free_position_data.html
- classwmx3_api_1_1_pitch_error_compensation_free_position_data.html

Qualified members:
- wmx3Api::PitchErrorCompensationFreePositionData::enable :: int enable
- wmx3Api::PitchErrorCompensationFreePositionData::pitchCount :: int pitchCount
- wmx3Api::PitchErrorCompensationFreePositionData::edgeDropoffDistance :: double edgeDropoffDistance
- wmx3Api::PitchErrorCompensationFreePositionData::options :: PitchErrorCompensationOptions options

## Overview

This class contains data for free position mode pitch error compensation for an axis. Also see Free Position Mode Parameters .

## Data members

Data member: int enable
Description: If 1, pitch error compensation is enabled. If 0, pitch error compensation is disabled.

Data member: double pitchPosition [ constants::maxPitchErrorCompPoints ]
Description: The position of each pitch point, in user units. Pitch positions must be specified in ascending order.

Data member: int pitchCount
Description: The number of pitch points. This value must be between 2 and maxPitchErrorCompPoints .

Data member: double pitchCompensationValue [ constants::maxPitchErrorCompPoints ]
Description: The offset at each pitch point, in user units.

Data member: double edgeDropoffDistance
Description: The distance beyond the first and last pitch points at which the offset reduces to 0, in user units. If this parameter is set to 0, the offset will not reduce to 0 at command positions beyond the first and last pitch points.

Data member: PitchErrorCompensationOptions options
Description: The pitch error compensation options.
