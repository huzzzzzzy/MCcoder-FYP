# wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventOutput::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov
- LinearIntplMov
- CoreMotionEventOutputFunctionArguments_LinearIntplMov
- CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov
- axisCount
- axis
- target
- maxVelocity
- maxAcc
- maxDec
- maxJerkAcc
- maxJerkDec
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
- structwmx3_api_1_1_core_motion_event_output_1_1_output_function_arguments_1_1_linear_intpl_mov.html
- structwmx3_api_1_1_core_motion_event_output_1_1_output_function_arguments_1_1_linear_intpl_mov.html

Qualified members:
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::axisCount :: unsigned int axisCount
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::type :: ProfileType::T type
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::velocity :: double velocity
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::acc :: double acc
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::dec :: double dec
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::jerkAcc :: double jerkAcc
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::jerkDec :: double jerkDec
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::jerkAccRatio :: double jerkAccRatio
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::jerkDecRatio :: double jerkDecRatio
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::accTime :: double accTime
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::decTime :: double decTime
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::startingVelocity :: double startingVelocity
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::endVelocity :: double endVelocity
- wmx3Api::CoreMotionEventOutput::OutputFunctionArguments::LinearIntplMov::secondVelocity :: double secondVelocity

## Overview

This structure contains arguments for the LinearIntplMov output function.

## Data members

Data member: unsigned int axisCount
Description: The number of axes of the motion.

Data member: int axis [ constants::maxEventInterpolationAxes ]
Description: The axes of the motion.

Data member: double target [ constants::maxEventInterpolationAxes ]
Description: The target positions of the motion.

Data member: double maxVelocity [ constants::maxEventInterpolationAxes ]
Description: The maximum velocities of the motion.

Data member: double maxAcc [ constants::maxEventInterpolationAxes ]
Description: The maximum accelerations of the motion.

Data member: double maxDec [ constants::maxEventInterpolationAxes ]
Description: The maximum decelerations of the motion.

Data member: double maxJerkAcc [ constants::maxEventInterpolationAxes ]
Description: The maximum acceleration jerks of the motion.

Data member: double maxJerkDec [ constants::maxEventInterpolationAxes ]
Description: The maximum deceleration jerks of the motion.

Data member: ProfileType::T type
Description: The profile of the motion.

Data member: double velocity
Description: The composite velocity of the motion.

Data member: double acc
Description: The composite acceleration of the motion.

Data member: double dec
Description: The composite deceleration of the motion.

Data member: double jerkAcc
Description: The composite acceleration jerk of the motion.

Data member: double jerkDec
Description: The composite deceleration jerk of the motion.

Data member: double jerkAccRatio
Description: The composite acceleration jerk ratio of the motion.

Data member: double jerkDecRatio
Description: The composite deceleration jerk ratio of the motion.

Data member: double accTime
Description: The composite acceleration time of the motion.

Data member: double decTime
Description: The composite deceleration time of the motion.

Data member: double startingVelocity
Description: The composite starting velocity of the motion.

Data member: double endVelocity
Description: The composite end velocity of the motion.

Data member: double secondVelocity
Description: The composite second velocity of the motion.

## SDK 3.7 项目用法

- [event](../../../../guide/sdk37-compat/event.md)
