# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::RemainingTime

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::RemainingTime
- RemainingTime
- TriggerEventInputFunctionArguments_RemainingTime
- TriggerEvent::TriggerEventInputFunctionArguments::RemainingTime
- axis
- invert
- timeMilliseconds

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_remaining_time.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_remaining_time.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::RemainingTime::axis :: unsigned int axis
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::RemainingTime::invert :: unsigned char invert
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::RemainingTime::timeMilliseconds :: double timeMilliseconds

## Overview

This structure contains arguments for the RemainingTime input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the result of the input function is inverted. The condition will be TRUE when the remaining time for the position command is greater than the specified value. The condition will be FALSE if the axis is not
executing a position command. If set to 0, the input function is processed normally.

Data member: double timeMilliseconds
Description: The time at which the condition becomes TRUE, in units of milliseconds.
