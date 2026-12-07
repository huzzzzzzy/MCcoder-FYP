# wmx3Api::ApiBufferEventOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferEventOutput
- ApiBufferEventOutput
- StartAPIBuffer
- HaltApiBuffer
- outputFunction
- output

Source pages:
- classwmx3_api_1_1_api_buffer_event_output.html
- classwmx3_api_1_1_api_buffer_event_output.html
- classwmx3_api_1_1_api_buffer_event_output.html

Qualified members:
- wmx3Api::ApiBufferEventOutput::outputFunction :: ApiBufferEventOutputType outputFunction

Enum values:
- wmx3Api::ApiBufferEventOutput::StartAPIBuffer
- wmx3Api::ApiBufferEventOutput::HaltApiBuffer

## Overview

This class defines event output functions that can be processed by the ApiBuffer module. Also see API Buffer Outputs .

Inheritance diagram for ApiBufferEventOutput:

Nested types:
- OutputFunctionArguments

## Data members

Data member: union OutputFunctionArguments
Description: This union defines the structs containing arguments for each output function. More...

Data member: ApiBufferEventOutputType outputFunction
Description: Specifies the event output function.

Data member: union wmx3Api::ApiBufferEventOutput::OutputFunctionArguments output
Description: Specifies the arguments for the event output function.

## Enumerator documentation

Enumerator: wmx3Api::ApiBufferEventOutput::StartAPIBuffer
Description: This output function starts the execution of an API buffer. The parameters for this output function are specified in the StartAPIBuffer structure of output .

Enumerator: wmx3Api::ApiBufferEventOutput::HaltApiBuffer
Description: This output function stops the execution of an API buffer. The parameters for this output function are specified in the HaltAPIBuffer structure of output .
