# wmx3Api::EventControl::Event::InputFunctionArguments::OpState

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::InputFunctionArguments::OpState
- OpState
- EventControl_Event_InputFunctionArguments_OpState
- EventControl::Event::InputFunctionArguments::OpState
- axis
- invert

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_op_state.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_input_function_arguments_1_1_op_state.html

Qualified members:
- wmx3Api::EventControl::Event::InputFunctionArguments::OpState::axis :: unsigned int axis
- wmx3Api::EventControl::Event::InputFunctionArguments::OpState::opState :: OperationState::T opState
- wmx3Api::EventControl::Event::InputFunctionArguments::OpState::invert :: unsigned char invert

## Overview

This structure contains arguments for the OpState input function type.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: OperationState::T opState
Description: The operation state at which the event output will trigger.

Data member: unsigned char invert
Description: If set to 1, the logic of the input function is inverted. The event will trigger when the axis operation state is not the specified operation state. If set to 0, the input function is processed normally.
