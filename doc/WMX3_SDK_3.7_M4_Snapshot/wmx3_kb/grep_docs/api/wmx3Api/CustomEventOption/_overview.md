# wmx3Api::CustomEventOption

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CustomEventOption
- CustomEventOption
- option
- initialState

Source pages:
- classwmx3_api_1_1_custom_event_option.html
- classwmx3_api_1_1_custom_event_option.html

Qualified members:
- wmx3Api::CustomEventOption::option :: EventOption option
- wmx3Api::CustomEventOption::initialState :: char initialState

## Overview

Reserved.

## Data members

Data member: EventOption option
Description: The options of the event.

Data member: char initialState
Description: If this value is set to 1, the event will be considered to have triggered already when it is defined enabled, or when it is enabled with the EnableEvent function. The only effect this has is that the event will not trigger when
the event condition is already satisfied when the event is enabled. The event condition must first become FALSE, and then become TRUE again before the event will trigger. If this value is set to 0, the event will immediately trigger if the
event condition is already satisfied when the event is enabled.
