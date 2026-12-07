# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::DistanceToTarget

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::DistanceToTarget
- DistanceToTarget
- TriggerEventInputFunctionArguments_DistanceToTarget
- TriggerEvent::TriggerEventInputFunctionArguments::DistanceToTarget
- axis
- invert
- distance

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_distance_to_target.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_distance_to_target.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::DistanceToTarget::axis :: unsigned int axis
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::DistanceToTarget::invert :: unsigned char invert
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::DistanceToTarget::distance :: double distance

## Overview

This structure contains arguments for the DistanceToTarget input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the result of the input function is inverted. The condition will be TRUE when the distance from the current position to the target position of the motion is greater than the specified value. The condition will be
FALSE if the axis is not executing a position command. If set to 0, the input function is processed normally.

Data member: double distance
Description: The distance at which the condition becomes TRUE, in user units.
