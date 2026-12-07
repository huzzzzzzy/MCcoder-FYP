# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::RemainingDistance

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::RemainingDistance
- RemainingDistance
- TriggerEventInputFunctionArguments_RemainingDistance
- TriggerEvent::TriggerEventInputFunctionArguments::RemainingDistance
- axis
- invert
- distance

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_remaining_distance.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_remaining_distance.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::RemainingDistance::axis :: unsigned int axis
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::RemainingDistance::invert :: unsigned char invert
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::RemainingDistance::distance :: double distance

## Overview

This structure contains arguments for the RemainingDistance input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the result of the input function is inverted. The condition will be TRUE when the remaining distance for the position command is greater than the specified value. The condition will be FALSE if the axis is not
executing a position command. If set to 0, the input function is processed normally.

Data member: double distance
Description: The distance at which the condition becomes TRUE, in user units.
