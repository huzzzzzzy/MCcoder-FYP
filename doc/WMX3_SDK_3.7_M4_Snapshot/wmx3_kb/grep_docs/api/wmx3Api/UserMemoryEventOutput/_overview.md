# wmx3Api::UserMemoryEventOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemoryEventOutput
- UserMemoryEventOutput
- SetMBit
- outputFunction
- output

Source pages:
- classwmx3_api_1_1_user_memory_event_output.html
- classwmx3_api_1_1_user_memory_event_output.html
- classwmx3_api_1_1_user_memory_event_output.html

Qualified members:
- wmx3Api::UserMemoryEventOutput::outputFunction :: UserMemoryEventOutputType outputFunction

Enum values:
- wmx3Api::UserMemoryEventOutput::SetMBit

## Overview

This class defines event output functions that can be processed by the UserMemory module. Also see User Memory Outputs .

Inheritance diagram for UserMemoryEventOutput:

Nested types:
- OutputFunctionArguments

## Data members

Data member: union OutputFunctionArguments
Description: This union defines the structs containing arguments for each output function. More...

Data member: UserMemoryEventOutputType outputFunction
Description: Specifies the event output function.

Data member: union wmx3Api::UserMemoryEventOutput::OutputFunctionArguments output
Description: Specifies the arguments for the event output function.

## Enumerator documentation

Enumerator: wmx3Api::UserMemoryEventOutput::SetMBit
Description: This output function sets a user memory output bit. If the user memory bit is changed by another function, this output function will not overwrite the user memory bit until this event is triggered again (see Triggering Events
). The parameters for this output function are specified in the SetMBit structure of output .
