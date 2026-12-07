# wmx3Api::TriggerEvent

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api

Aliases:
- wmx3Api::TriggerEvent
- TriggerEvent
- inputFunction
- input
- outputFunction
- output

Source pages:
- classwmx3_api_1_1_trigger_event.html
- classwmx3_api_1_1_trigger_event.html

Qualified members:
- wmx3Api::TriggerEvent::inputFunction :: TriggerEventInputFunction::T inputFunction
- wmx3Api::TriggerEvent::outputFunction :: TriggerEventOutputFunction::T outputFunction

## Overview

This class describes an event used in trigger motion.

Nested types:
- TriggerEventInputFunctionArguments
- TriggerEventOutputFunctionArguments

## Data members

Data member: union TriggerEventInputFunctionArguments
Description: This union defines the structs containing arguments for each input function type. More...

Data member: union TriggerEventOutputFunctionArguments
Description: This union defines the structs containing arguments for each input function type. More...

Data member: TriggerEventInputFunction::T inputFunction
Description: The input function (condition) of the trigger event. The struct of the "input" union that is used depends on the selection of the input function.

Data member: union wmx3Api::TriggerEvent::TriggerEventInputFunctionArguments input
Description: Arguments for the input function of the trigger event.

Data member: TriggerEventOutputFunction::T outputFunction
Description: The output function (action) of the trigger event. The struct of the "output" union that is used depends on the selection of the output function.

Data member: union wmx3Api::TriggerEvent::TriggerEventOutputFunctionArguments output
Description: Arguments for the output function of the trigger event.
