# wmx3Api::TriggerEvents

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEvents
- TriggerEvents
- numEvents
- event

Source pages:
- classwmx3_api_1_1_trigger_events.html
- classwmx3_api_1_1_trigger_events.html

Qualified members:
- wmx3Api::TriggerEvents::numEvents :: unsigned int numEvents

## Overview

This class contains a trigger consisting of multiple events that is used in trigger motion.

## Data members

Data member: unsigned int numEvents
Description: The number of defined events. This value must be between 1 and maxTriggerEvents .

Data member: TriggerEvent event [ constants::maxTriggerEvents ]
Description: An array containing the defined events. The first numEvents indices will contain the defined events.
