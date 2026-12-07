# wmx3Api::PitchErrorCompensationOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::PitchErrorCompensationOptions
- PitchErrorCompensationOptions
- catchUpVelocity
- catchUpAcc
- originPositionType
- alignmentType
- preventCatchUpMotion

Source pages:
- classwmx3_api_1_1_pitch_error_compensation_options.html
- classwmx3_api_1_1_pitch_error_compensation_options.html

Qualified members:
- wmx3Api::PitchErrorCompensationOptions::catchUpVelocity :: double catchUpVelocity
- wmx3Api::PitchErrorCompensationOptions::catchUpAcc :: double catchUpAcc
- wmx3Api::PitchErrorCompensationOptions::originPositionType :: PitchErrorCompensationOriginPositionType::T originPositionType
- wmx3Api::PitchErrorCompensationOptions::alignmentType :: PitchErrorCompensationAlignmentType::T alignmentType
- wmx3Api::PitchErrorCompensationOptions::preventCatchUpMotion :: bool preventCatchUpMotion

## Overview

This class contains options for pitch error compensation.

## Data members

Data member: double catchUpVelocity
Description: The velocity at which to apply the initial offset when pitch error compensation is started. If this value is 0, the initial offset will be applied instantly, potentially causing the compensated command position to change
suddenly. Also see Catch Up Motion (Pitch Error Compensation) and Catch Up Motion (Two-Dimensional Pitch Error Compensation) .

Data member: double catchUpAcc
Description: The acceleration at which to apply the initial offset when pitch error compensation is started. If this value is 0, the initial offset will be applied instantly, potentially causing the compensated command position to change
suddenly.

Data member: PitchErrorCompensationOriginPositionType::T originPositionType
Description: The type of pitch origin position that is specified for pitch error compensation. This determines whether the pitchOriginPosition parameter (or the pitchOriginPosition parameter for two-dimensional pitch error compensation) is
an absolute position or a relative position (relative to the position of the axis when pitch error compensation is enabled).

Data member: PitchErrorCompensationAlignmentType::T alignmentType
Description: The type of alignment of the pitch points. Currently, only AlignBeforeCompensation is available.

Data member: bool preventCatchUpMotion
Description: If this option is set to false, when pitch error compensation is started, the initial offset is applied using the specified catchUpVelocity and catchUpAcc . If this option is set to true, when pitch error compensation is
started, the axis command position is changed so that the compensated command position that is sent to the servo does not change. Also see Prevent Catch Up Motion (Pitch Error Compensation) and Prevent Catch Up Motion (Two-Dimensional Pitch
Error Compensation) .
