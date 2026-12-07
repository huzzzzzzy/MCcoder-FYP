# wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::StartMultiplePos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventOutput::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::StartMultiplePos
- StartMultiplePos
- CoreMotionEventOutputFunctionArguments_StartMultiplePos
- CoreMotionEventOutput::OutputFunctionArguments::StartMultiplePos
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

Source pages:
- structwmx3_api_1_1_core_motion_event_output_1_1_output_function_arguments_1_1_start_multiple_pos.html
- structwmx3_api_1_1_core_motion_event_output_1_1_output_function_arguments_1_1_start_multiple_pos.html

Qualified members:
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::StartMultiplePos::axisCount :: unsigned int axisCount

## Overview

This structure contains arguments for the StartMultiplePos output function.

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

## SDK 3.7 项目用法

- [event](../../../../guide/sdk37-compat/event.md)
