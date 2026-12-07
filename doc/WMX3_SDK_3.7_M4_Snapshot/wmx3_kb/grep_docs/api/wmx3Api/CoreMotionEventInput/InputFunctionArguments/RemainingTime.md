# wmx3Api::CoreMotionEventInput::InputFunctionArguments::RemainingTime

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::CoreMotionEventInput::InputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::RemainingTime
- RemainingTime
- CoreMotionEventInputFunctionArguments_RemainingTime
- CoreMotionEventInput::InputFunctionArguments::RemainingTime
- axis
- invert
- timeMilliseconds
- disableIdleAxisTrigger

Source pages:
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_remaining_time.html
- structwmx3_api_1_1_core_motion_event_input_1_1_input_function_arguments_1_1_remaining_time.html

Qualified members:
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::RemainingTime::axis :: unsigned int axis
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::RemainingTime::invert :: unsigned char invert
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::RemainingTime::timeMilliseconds :: double timeMilliseconds
- wmx3Api::CoreMotionEventInput::InputFunctionArguments::RemainingTime::disableIdleAxisTrigger :: unsigned char disableIdleAxisTrigger

## Overview

This structure contains arguments for the RemainingTime input function.

## Data members

Data member: unsigned int axis
Description: The axis to monitor.

Data member: unsigned char invert
Description: If set to 1, the condition for the event to trigger is inverted. If set to 0, the event triggers normally.

Data member: double timeMilliseconds
Description: The time at which the event is triggered, in milliseconds.

Data member: unsigned char disableIdleAxisTrigger
Description: If set to 1, the event will not trigger while the axis is in the Idle operation state. If set to 0, the event will trigger when the axis is in the Idle operation state.
