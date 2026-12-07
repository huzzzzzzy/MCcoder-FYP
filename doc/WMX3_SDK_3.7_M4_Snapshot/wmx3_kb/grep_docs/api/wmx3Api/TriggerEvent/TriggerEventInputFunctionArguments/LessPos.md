# wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::LessPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::LessPos
- LessPos
- TriggerEventInputFunctionArguments_LessPos
- TriggerEvent::TriggerEventInputFunctionArguments::LessPos
- axis
- pos
- disablePositiveDirection
- disableNegativeDirection
- useFeedback
- invert

Source pages:
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_less_pos.html
- structwmx3_api_1_1_trigger_event_1_1_trigger_event_input_function_arguments_1_1_less_pos.html

Qualified members:
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::LessPos::axis :: unsigned int axis
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::LessPos::pos :: double pos
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::LessPos::disablePositiveDirection :: unsigned char disablePositiveDirection
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::LessPos::disableNegativeDirection :: unsigned char disableNegativeDirection
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::LessPos::useFeedback :: unsigned char useFeedback
- wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments::LessPos::invert :: unsigned char invert

## Overview

This structure contains arguments for the LessPos input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double pos
Description: The position at which the condition becomes TRUE.

Data member: unsigned char disablePositiveDirection
Description: If 0, process the input function normally. If 1, the condition will not become TRUE while the axis is stationary or traveling in the positive direction.

Data member: unsigned char disableNegativeDirection
Description: If 0, process the input function normally. If 1, the condition will not become TRUE while the axis is stationary or traveling in the negative direction.

Data member: unsigned char useFeedback
Description: If 0, the command position will be monitored. If 1, the feedback position will be monitored.

Data member: unsigned char invert
Description: If set to 1, the result of the input function is inverted. The condition will be TRUE when the axis position is not less than the specified position. If set to 0, the input function is processed normally.
