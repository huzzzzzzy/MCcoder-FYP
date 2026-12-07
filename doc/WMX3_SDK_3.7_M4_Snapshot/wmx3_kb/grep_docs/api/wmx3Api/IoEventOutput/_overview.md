# wmx3Api::IOEventOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::IOEventOutput
- IOEventOutput
- SetIOOutBit
- outputFunction
- output

Source pages:
- classwmx3_api_1_1_io_event_output.html
- classwmx3_api_1_1_io_event_output.html
- classwmx3_api_1_1_io_event_output.html

Qualified members:
- wmx3Api::IOEventOutput::outputFunction :: IOEventOutputType outputFunction

Enum values:
- wmx3Api::IOEventOutput::SetIOOutBit

## Overview

This class defines event output functions that can be processed by the IO module. Also see I/O Outputs .

Inheritance diagram for IOEventOutput:

Nested types:
- OutputFunctionArguments

## Data members

Data member: union OutputFunctionArguments
Description: This union defines the structs containing arguments for each output function. More...

Data member: IOEventOutputType outputFunction
Description: Specifies the event output function.

Data member: union wmx3Api::IOEventOutput::OutputFunctionArguments output
Description: Specifies the arguments for the event output function.

## Enumerator documentation

Enumerator: wmx3Api::IOEventOutput::SetIOOutBit
Description: This output function sets an I/O output bit. If the I/O output bit is changed by another function, this output function will not overwrite the I/O output bit until this event is triggered again (see Triggering Events ). The
parameters for this output function are specified in the SetIOOutBit structure of output .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
