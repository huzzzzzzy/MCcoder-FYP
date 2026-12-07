# wmx3Api::EventControl::Event::OutputFunctionArguments::StartMultiplePos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartMultiplePos
- StartMultiplePos
- EventControl_Event_OutputFunctionArguments_StartMultiplePos
- EventControl::Event::OutputFunctionArguments::StartMultiplePos
- axisCount
- axis
- target
- type
- velocity
- acc
- dec
- jerkAcc
- jerkDec
- jerkAccRatio
- jerkDecRatio
- accTime
- decTime
- startingVelocity
- endVelocity
- secondVelocity
- singleShot
- disableAfterActivate

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_start_multiple_pos.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_start_multiple_pos.html

Qualified members:
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartMultiplePos::axisCount :: unsigned int axisCount
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartMultiplePos::singleShot :: unsigned char singleShot
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartMultiplePos::disableAfterActivate :: unsigned char disableAfterActivate

## Overview

This structure contains arguments for the StartMultiplePos output function type.

## Data members

Data member: unsigned int axisCount
Description: The number of axes of the motion.

Data member: int axis [ constants::maxEventInterpolationAxes ]
Description: The axes of the motion.

Data member: double target [ constants::maxEventInterpolationAxes ]
Description: The target positions of the motion.

Data member: ProfileType::T type [ constants::maxEventInterpolationAxes ]
Description: The profiles of the motion.

Data member: double velocity [ constants::maxEventInterpolationAxes ]
Description: The velocities of the motion.

Data member: double acc [ constants::maxEventInterpolationAxes ]
Description: The accelerations of the motion.

Data member: double dec [ constants::maxEventInterpolationAxes ]
Description: The decelerations of the motion.

Data member: double jerkAcc [ constants::maxEventInterpolationAxes ]
Description: The acceleration jerks of the motion.

Data member: double jerkDec [ constants::maxEventInterpolationAxes ]
Description: The deceleration jerks of the motion.

Data member: double jerkAccRatio [ constants::maxEventInterpolationAxes ]
Description: The acceleration jerk ratios of the motion.

Data member: double jerkDecRatio [ constants::maxEventInterpolationAxes ]
Description: The deceleration jerk ratios of the motion.

Data member: double accTime [ constants::maxEventInterpolationAxes ]
Description: The acceleration times of the motion.

Data member: double decTime [ constants::maxEventInterpolationAxes ]
Description: The deceleration times of the motion.

Data member: double startingVelocity [ constants::maxEventInterpolationAxes ]
Description: The starting velocities of the motion.

Data member: double endVelocity [ constants::maxEventInterpolationAxes ]
Description: The end velocities of the motion.

Data member: double secondVelocity [ constants::maxEventInterpolationAxes ]
Description: The second velocities of the motion.

Data member: unsigned char singleShot
Description: If set to 1, the output function is single shot, and the entire event will be deleted after the output function is executed. If set to 0, the event is not deleted after the output function is executed, and may be triggered
again.

Data member: unsigned char disableAfterActivate
Description: If set to 1, the event will be disabled after the output function is executed. The event is not deleted, and it may be enabled again using the EnableEvent API function. If set to 0, the event remains enabled after the output
function is executed.
