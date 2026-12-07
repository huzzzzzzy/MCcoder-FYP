# wmx3Api::Trigger

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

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
