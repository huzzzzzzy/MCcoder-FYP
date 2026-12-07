# wmx3Api::EventControl::Event::OutputFunctionArguments::SetIOOutBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetIOOutBit
- SetIOOutBit
- EventControl_Event_OutputFunctionArguments_SetIOOutBit
- EventControl::Event::OutputFunctionArguments::SetIOOutBit
- byteAddress
- bitAddress
- invert
- singleShot
- disableAfterActivate
- setOffState

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_set_i_o_out_bit.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_set_i_o_out_bit.html

Qualified members:
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetIOOutBit::byteAddress :: unsigned int byteAddress
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetIOOutBit::bitAddress :: unsigned char bitAddress
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetIOOutBit::invert :: unsigned char invert
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetIOOutBit::singleShot :: unsigned char singleShot
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetIOOutBit::disableAfterActivate :: unsigned char disableAfterActivate
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetIOOutBit::setOffState :: unsigned char setOffState

## Overview

This structure contains arguments for the SetIOOutBit output function type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the I/O output bit.

Data member: unsigned char bitAddress
Description: The bit address of the I/O output bit.

Data member: unsigned char invert
Description: If set to 1, the I/O output bit will be set to 0 when the event is triggered. If set to 0, the I/O output bit will be set to 1 normally.

Data member: unsigned char singleShot
Description: If set to 1, the output function is single shot, and the entire event will be deleted after the output function is executed. If set to 0, the event is not deleted after the output function is executed, and may be triggered
again.

Data member: unsigned char disableAfterActivate
Description: If set to 1, the event will be disabled after the output function is executed. The event is not deleted, and it may be enabled again using the EnableEvent API function. If set to 0, the event remains enabled after the output
function is executed.

Data member: unsigned char setOffState
Description: If set to 1, the I/O output bit will be set to 0 when the input function is FALSE (i.e. when the event is not triggered), in addition to the I/O output bit being set to 1 when the input function is TRUE (i.e. when the event is
triggered). Once the I/O output bit is set to 0 this way, this event output function will not be set it to 0 again until the input function becomes TRUE and then FALSE again (so the I/O output bit may be overwritten by other functions). If
the invert parameter is set to 1, the I/O output bit will be set to 1 when the input function is FALSE and set 0 when the input function is TRUE. If this parameter is set to 0, the I/O output bit will only be set when the event is
triggered.
