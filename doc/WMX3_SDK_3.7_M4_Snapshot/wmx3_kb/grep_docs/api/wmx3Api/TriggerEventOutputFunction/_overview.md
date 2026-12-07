# wmx3Api::TriggerEventOutputFunction

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerEventOutputFunction
- TriggerEventOutputFunction
- TriggerMotion
- SetReg

Source pages:
- classwmx3_api_1_1_trigger_event_output_function.html
- classwmx3_api_1_1_trigger_event_output_function.html

Enum values:
- wmx3Api::TriggerEventOutputFunction::TriggerMotion
- wmx3Api::TriggerEventOutputFunction::SetReg

## Overview

This enumerator class enumerates the output functions (actions) of trigger events. Also see Output Functions .

## Enumerator documentation

Enumerator: wmx3Api::TriggerEventOutputFunction::TriggerMotion
Description: Execute the trigger motion when the condition becomes TRUE. This output function uses the parameters in the TriggerMotion structure of TriggerEvent .

Enumerator: wmx3Api::TriggerEventOutputFunction::SetReg
Description: Set the value of the specified register to 1 when the condition becomes TRUE, and 0 when the condition becomes FALSE. Each trigger motion has 8 registers that may be used to temporarily store the results of input functions.
This output function uses the parameters in the SetReg structure of TriggerEvent .
