# wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos
- LinearIntplPos
- EventControl_Event_OutputFunctionArguments_LinearIntplPos
- EventControl::Event::OutputFunctionArguments::LinearIntplPos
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
- singleShot
- disableAfterActivate

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_linear_intpl_pos.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_linear_intpl_pos.html

Qualified members:
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::axisCount :: unsigned int axisCount
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::type :: ProfileType::T type
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::velocity :: double velocity
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::acc :: double acc
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::dec :: double dec
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::jerkAcc :: double jerkAcc
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::jerkDec :: double jerkDec
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::jerkAccRatio :: double jerkAccRatio
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::jerkDecRatio :: double jerkDecRatio
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::accTime :: double accTime
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::decTime :: double decTime
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::startingVelocity :: double startingVelocity
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::endVelocity :: double endVelocity
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::secondVelocity :: double secondVelocity
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::singleShot :: unsigned char singleShot
- wmx3Api::EventControl::Event::OutputFunctionArguments::LinearIntplPos::disableAfterActivate :: unsigned char disableAfterActivate

## Overview

This structure contains arguments for the LinearIntplPos output function type.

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

Data member: unsigned char singleShot
Description: If set to 1, the output function is single shot, and the entire event will be deleted after the output function is executed. If set to 0, the event is not deleted after the output function is executed, and may be triggered
again.

Data member: unsigned char disableAfterActivate
Description: If set to 1, the event will be disabled after the output function is executed. The event is not deleted, and it may be enabled again using the EnableEvent API function. If set to 0, the event remains enabled after the output
function is executed.
