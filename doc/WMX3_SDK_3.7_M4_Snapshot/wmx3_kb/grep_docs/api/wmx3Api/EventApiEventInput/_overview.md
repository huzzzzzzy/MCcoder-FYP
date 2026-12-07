# wmx3Api::EventApiEventInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::EventApiEventInput
- EventApiEventInput
- None
- AnotherEvent
- DelayAnotherEvent
- OrEvent
- AndEvent
- XorEvent
- DeviceCloseEvent
- DeviceTimeoutEvent
- inputFunction
- input

Source pages:
- classwmx3_api_1_1_event_api_event_input.html
- classwmx3_api_1_1_event_api_event_input.html
- classwmx3_api_1_1_event_api_event_input.html

Qualified members:
- wmx3Api::EventApiEventInput::inputFunction :: EventApiEventInputType inputFunction

Enum values:
- wmx3Api::EventApiEventInput::None
- wmx3Api::EventApiEventInput::AnotherEvent
- wmx3Api::EventApiEventInput::DelayAnotherEvent
- wmx3Api::EventApiEventInput::OrEvent
- wmx3Api::EventApiEventInput::AndEvent
- wmx3Api::EventApiEventInput::XorEvent
- wmx3Api::EventApiEventInput::DeviceCloseEvent
- wmx3Api::EventApiEventInput::DeviceTimeoutEvent

## Overview

This class defines event input functions that can be processed by the Event module. Also see Event Inputs .

Inheritance diagram for EventApiEventInput:

Nested types:
- InputFunctionArguments

## Data members

Data member: union InputFunctionArguments
Description: This union defines the structs containing arguments for each input function. More...

Data member: EventApiEventInputType inputFunction
Description: Specifies the event input function.

Data member: union wmx3Api::EventApiEventInput::InputFunctionArguments input
Description: Specifies the arguments for the event input function.

## Enumerator documentation

Enumerator: wmx3Api::EventApiEventInput::None
Description: The input function has no condition. The event never triggers.

Enumerator: wmx3Api::EventApiEventInput::AnotherEvent
Description: This input function triggers the event when another event triggers. This event also triggers if the condition for the other event is satisfied at the time that this event is enabled. The parameters for this input function are
specified in the AnotherEvent structure of input .

Enumerator: wmx3Api::EventApiEventInput::DelayAnotherEvent
Description: This input function triggers the event when the input function of another event remains continuously triggered for the specified amount of time. The parameters for this input function are specified in the DelayAnotherEvent
structure of input .

Enumerator: wmx3Api::EventApiEventInput::OrEvent
Description: This input function triggers the event when either of two other events triggers. The parameters for this input function are specified in the OrEvent structure of input .

Enumerator: wmx3Api::EventApiEventInput::AndEvent
Description: This input function triggers the event when both of two other events trigger. The parameters for this input function are specified in the AndEvent structure of input .

Enumerator: wmx3Api::EventApiEventInput::XorEvent
Description: This input function triggers the event when one but not both of two other events triggers. The parameters for this input function are specified in the XorEvent structure of input .

Enumerator: wmx3Api::EventApiEventInput::DeviceCloseEvent
Description: This input function triggers the event when the specified device closes. The parameters for this input function are specified in the DeviceCloseEvent structure of input .

Enumerator: wmx3Api::EventApiEventInput::DeviceTimeoutEvent
Description: This input function triggers the event when the watchdog timer of the specified device indicates that the device has timed out. The parameters for this input function are specified in the DeviceTimeoutEvent structure of input .
