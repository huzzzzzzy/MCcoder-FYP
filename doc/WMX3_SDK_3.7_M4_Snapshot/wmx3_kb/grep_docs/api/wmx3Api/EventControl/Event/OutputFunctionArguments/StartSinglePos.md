# wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos
- StartSinglePos
- EventControl_Event_OutputFunctionArguments_StartSinglePos
- EventControl::Event::OutputFunctionArguments::StartSinglePos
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
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_start_single_pos.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_start_single_pos.html

Qualified members:
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::axis :: int axis
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::target :: double target
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::type :: ProfileType::T type
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::velocity :: double velocity
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::acc :: double acc
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::dec :: double dec
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::jerkAcc :: double jerkAcc
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::jerkDec :: double jerkDec
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::jerkAccRatio :: double jerkAccRatio
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::jerkDecRatio :: double jerkDecRatio
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::accTime :: double accTime
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::decTime :: double decTime
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::startingVelocity :: double startingVelocity
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::endVelocity :: double endVelocity
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::secondVelocity :: double secondVelocity
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::singleShot :: unsigned char singleShot
- wmx3Api::EventControl::Event::OutputFunctionArguments::StartSinglePos::disableAfterActivate :: unsigned char disableAfterActivate

## Overview

This structure contains arguments for the StartSinglePos output function type.

## Data members

Data member: int axis
Description: The axis of the motion.

Data member: double target
Description: The target position of the motion.

Data member: ProfileType::T type
Description: The profile of the motion.

Data member: double velocity
Description: The velocity of the motion.

Data member: double acc
Description: The acceleration of the motion.

Data member: double dec
Description: The deceleration of the motion.

Data member: double jerkAcc
Description: The acceleration jerk of the motion.

Data member: double jerkDec
Description: The deceleration jerk of the motion.

Data member: double jerkAccRatio
Description: The acceleration jerk ratio of the motion.

Data member: double jerkDecRatio
Description: The deceleration jerk ratio of the motion.

Data member: double accTime
Description: The acceleration time of the motion.

Data member: double decTime
Description: The deceleration time of the motion.

Data member: double startingVelocity
Description: The starting velocity of the motion.

Data member: double endVelocity
Description: The end velocity of the motion.

Data member: double secondVelocity
Description: The second velocity of the motion.

Data member: unsigned char singleShot
Description: If set to 1, the output function is single shot, and the entire event will be deleted after the output function is executed. If set to 0, the event is not deleted after the output function is executed, and may be triggered
again.

Data member: unsigned char disableAfterActivate
Description: If set to 1, the event will be disabled after the output function is executed. The event is not deleted, and it may be enabled again using the EnableEvent API function. If set to 0, the event remains enabled after the output
function is executed.
