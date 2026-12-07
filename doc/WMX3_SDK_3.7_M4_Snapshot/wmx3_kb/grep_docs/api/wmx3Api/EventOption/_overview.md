# wmx3Api::EventOption

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::EventOption
- EventOption
- singleShot
- disableAfterActivate
- enable

Source pages:
- classwmx3_api_1_1_event_option.html
- classwmx3_api_1_1_event_option.html

Qualified members:
- wmx3Api::EventOption::singleShot :: bool singleShot
- wmx3Api::EventOption::disableAfterActivate :: bool disableAfterActivate
- wmx3Api::EventOption::enable :: bool enable

## Overview

This class contains the options of an event.

## Data members

Data member: bool singleShot
Description: If this value is set to 1, the event will automatically clear itself after it is triggered. The event ID of that event may be reused by a newly defined event. The event will not clear itself if the event output function failed
to execute because of an error, so that the event can attempt to execute the output function again during the next communication cycle. If this value is set to 0, the event will not clear itself.

Data member: bool disableAfterActivate
Description: If this value is set to 1, the enabled state of the event will automatically change to 0 after it is triggered. The event will remain defined, but will not trigger again until it is reenabled with the EnableEvent function. The
event will not disable itself if the event output function failed to execute because of an error, so that the event can attempt to execute the output function again during the next communication cycle. If this value is set to 0, the event
will remain enabled after it is triggered. The event may trigger again if the event condition becomes FALSE, and then becomes TRUE again.

Data member: bool enable
Description: If this value is set to 1, the event will start enabled after being defined. The event may immediately trigger. If this value is set to 0, the event will start disabled and must be enabled with the EnableEvent function before
it can trigger.

## SDK 3.7 项目用法

- [event](../../../guide/sdk37-compat/event.md)
