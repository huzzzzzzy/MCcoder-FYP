# wmx3Api::EventControl::Event

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event
- Event
- EventControl_Event
- EventControl::Event
- inputFunction
- input
- outputFunction
- output
- enabled

Source pages:
- classwmx3_api_1_1_event_control_1_1_event.html
- classwmx3_api_1_1_event_control_1_1_event.html

Qualified members:
- wmx3Api::EventControl::Event::inputFunction :: EventInputFunction::T inputFunction
- wmx3Api::EventControl::Event::outputFunction :: EventOutputFunction::T outputFunction
- wmx3Api::EventControl::Event::enabled :: unsigned char enabled

## Overview

This class defines an event. This class is deprecated and will be removed in a future version. Use the EventInput and EventOutput classes and their inherited classes instead.

Nested types:
- InputFunctionArguments
- OutputFunctionArguments

## Data members

Data member: union InputFunctionArguments
Description: This union defines the structs containing arguments for each input function type. More...

Data member: union OutputFunctionArguments
Description: This union defines the structs containing arguments for each input function type. More...

Data member: EventInputFunction::T inputFunction
Description: The input function of the event. The struct of the "input" union that is used depends on the selection of the input function.

Data member: union wmx3Api::EventControl::Event::InputFunctionArguments input
Description: Arguments for the input function of the event.

Data member: EventOutputFunction::T outputFunction
Description: The output function of the event. The struct of the "output" union that is used depends on the selection of the output function.

Data member: union wmx3Api::EventControl::Event::OutputFunctionArguments output
Description: Arguments for the output function of the event.

Data member: unsigned char enabled
Description: 0: Event is disabled, 1: Event is enabled. If this class is used as a parameter for the SetEvent function, this value determines the initial enabled state of the event. If this class is used as a parameter for the GetEvent
function, this value will contain the current enabled state of the event.
