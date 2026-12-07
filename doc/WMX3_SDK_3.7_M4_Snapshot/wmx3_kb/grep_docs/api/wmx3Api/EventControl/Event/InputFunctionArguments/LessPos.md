# wmx3Api::EventControl::Event::InputFunctionArguments::LessPos

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::LessPos
- LessPos
- EventControl_Event_InputFunctionArguments_LessPos
- EventControl::Event::InputFunctionArguments::LessPos
- axis
- pos
- disablePositiveDirection
- disableNegativeDirection
- useFeedback
- invert

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_less_pos.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_less_pos.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::LessPos::axis :: unsigned int axis
- wmx3Api::EventControl::Event::InputFunctionArguments::LessPos::pos :: double pos
- wmx3Api::EventControl::Event::InputFunctionArguments::LessPos::disablePositiveDirection :: unsigned char disablePositiveDirection
- wmx3Api::EventControl::Event::InputFunctionArguments::LessPos::disableNegativeDirection :: unsigned char disableNegativeDirection
- wmx3Api::EventControl::Event::InputFunctionArguments::LessPos::useFeedback :: unsigned char useFeedback
- wmx3Api::EventControl::Event::InputFunctionArguments::LessPos::invert :: unsigned char invert

## Overview

This structure contains arguments for the LessPos input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: double pos
Description: The position at which the event output will trigger.

Data member: unsigned char disablePositiveDirection
Description: If 0, process the input function normally. If 1, the event output will not trigger while the axis is stationary or traveling in the positive direction.

Data member: unsigned char disableNegativeDirection
Description: If 0, process the input function normally. If 1, the event output will not trigger while the axis is stationary or traveling in the negative direction.

Data member: unsigned char useFeedback
Description: If 0, the command position will be monitored. If 1, the feedback position will be monitored.

Data member: unsigned char invert
Description: If set to 1, the logic of the input function is inverted. The event will trigger when the axis position is not less than the specified position. If set to 0, the input function is processed normally.
