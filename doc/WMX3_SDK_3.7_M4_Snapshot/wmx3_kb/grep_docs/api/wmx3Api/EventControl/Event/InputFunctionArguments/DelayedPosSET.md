# wmx3Api::EventControl::Event::InputFunctionArguments::DelayedPosSET

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayedPosSET
- DelayedPosSET
- EventControl_Event_InputFunctionArguments_DelayedPosSET
- EventControl::Event::InputFunctionArguments::DelayedPosSET
- axis
- invert

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_delayed_pos_s_e_t.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_delayed_pos_s_e_t.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayedPosSET::axis :: unsigned int axis
- wmx3Api::EventControl::Event::InputFunctionArguments::DelayedPosSET::invert :: unsigned char invert

## Overview

This structure contains arguments for the DelayedPosSET input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the logic of the input function is inverted. The event will trigger when the axis delayed position set signal is 0. If set to 0, the input function is processed normally.
