# wmx3Api::Trigger

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api

Aliases:
- wmx3Api::Trigger
- Trigger
- triggerAxis
- triggerType
- triggerValue

Source pages:
- classwmx3_api_1_1_trigger.html
- classwmx3_api_1_1_trigger.html

Qualified members:
- wmx3Api::Trigger::triggerAxis :: int triggerAxis
- wmx3Api::Trigger::triggerType :: TriggerType::T triggerType
- wmx3Api::Trigger::triggerValue :: double triggerValue

## Overview

This class describes a basic trigger condition used for trigger motion.

## Data members

Data member: int triggerAxis
Description: The axis to reference when checking for the trigger condition.

Data member: TriggerType::T triggerType
Description: The trigger type that determines the trigger condition.

Data member: double triggerValue
Description: An additional value that defines the trigger condition. The meaning of this value depends on the triggerType.
