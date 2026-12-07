# wmx3Api::EventControl::Event::OutputFunctionArguments::OverrideVelSingleAxis

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::OutputFunctionArguments::OverrideVelSingleAxis
- OverrideVelSingleAxis
- EventControl_Event_OutputFunctionArguments_OverrideVelSingleAxis
- EventControl::Event::OutputFunctionArguments::OverrideVelSingleAxis
- axis
- velocity
- singleShot
- disableAfterActivate

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_override_vel_single_axis.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_override_vel_single_axis.html

Qualified members:
- wmx3Api::EventControl::Event::OutputFunctionArguments::OverrideVelSingleAxis::axis :: int axis
- wmx3Api::EventControl::Event::OutputFunctionArguments::OverrideVelSingleAxis::velocity :: double velocity
- wmx3Api::EventControl::Event::OutputFunctionArguments::OverrideVelSingleAxis::singleShot :: unsigned char singleShot
- wmx3Api::EventControl::Event::OutputFunctionArguments::OverrideVelSingleAxis::disableAfterActivate :: unsigned char disableAfterActivate

## Overview

This structure contains arguments for the OverrideVelSingleAxis output function type.

## Data members

Data member: int axis
Description: The axis to stop.

Data member: double velocity
Description: The velocity of the motion.

Data member: unsigned char singleShot
Description: If set to 1, the output function is single shot, and the entire event will be deleted after the output function is executed. If set to 0, the event is not deleted after the output function is executed, and may be triggered
again.

Data member: unsigned char disableAfterActivate
Description: If set to 1, the event will be disabled after the output function is executed. The event is not deleted, and it may be enabled again using the EnableEvent API function. If set to 0, the event remains enabled after the output
function is executed.
