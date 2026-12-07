# wmx3Api::EventApiEventOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::EventApiEventOutput
- EventApiEventOutput
- None
- EnableAnotherEvent
- outputFunction
- output

Source pages:
- classwmx3_api_1_1_event_api_event_output.html
- classwmx3_api_1_1_event_api_event_output.html
- classwmx3_api_1_1_event_api_event_output.html

Qualified members:
- wmx3Api::EventApiEventOutput::outputFunction :: EventApiEventOutputType outputFunction

Enum values:
- wmx3Api::EventApiEventOutput::None
- wmx3Api::EventApiEventOutput::EnableAnotherEvent

## Overview

This class defines event output functions that can be processed by the Event module. Also see Event Outputs .

Inheritance diagram for EventApiEventOutput:

Nested types:
- OutputFunctionArguments

## Data members

Data member: union OutputFunctionArguments
Description: This union defines the structs containing arguments for each output function. More...

Data member: EventApiEventOutputType outputFunction
Description: Specifies the event output function.

Data member: union wmx3Api::EventApiEventOutput::OutputFunctionArguments output
Description: Specifies the arguments for the event output function.

## Enumerator documentation

Enumerator: wmx3Api::EventApiEventOutput::None
Description: The output function has no action. No action is executed when the event is triggered.

Enumerator: wmx3Api::EventApiEventOutput::EnableAnotherEvent
Description: This output function sets the enabled state of another event to enabled. If the enabled state of the specified event is changed by another function, this output function will not overwrite the enabled state of that event until
this event is triggered again (see Triggering Events ). The parameters for this output function are specified in the EnableAnotherEvent structure of output .
