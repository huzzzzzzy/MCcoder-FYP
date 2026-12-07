# wmx3Api::EventControl::Event::OutputFunctionArguments::SetMBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::EventControl::Event::OutputFunctionArguments
Manual version: 3.6u1

Aliases:
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetMBit
- SetMBit
- EventControl_Event_OutputFunctionArguments_SetMBit
- EventControl::Event::OutputFunctionArguments::SetMBit
- byteAddress
- bitAddress
- invert
- singleShot
- disableAfterActivate
- setOffState

Source pages:
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_set_m_bit.html
- structwmx3_api_1_1_event_control_1_1_event_1_1_output_function_arguments_1_1_set_m_bit.html

Qualified members:
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetMBit::byteAddress :: unsigned int byteAddress
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetMBit::bitAddress :: unsigned char bitAddress
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetMBit::invert :: unsigned char invert
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetMBit::singleShot :: unsigned char singleShot
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetMBit::disableAfterActivate :: unsigned char disableAfterActivate
- wmx3Api::EventControl::Event::OutputFunctionArguments::SetMBit::setOffState :: unsigned char setOffState

## Overview

This structure contains arguments for the SetMBit output function type.

## Data members

Data member: unsigned int byteAddress
Description: The byte address of the user memory bit.

Data member: unsigned char bitAddress
Description: The bit address of the user memory bit.

Data member: unsigned char invert
Description: If set to 1, the user memory bit is set to 0 when the event is triggered. If set to 0, the user memory bit will be set to 1 normally.

Data member: unsigned char singleShot
Description: If set to 1, the output function is single shot, and the entire event will be deleted after the output function is executed. If set to 0, the event is not deleted after the output function is executed, and may be triggered
again.

Data member: unsigned char disableAfterActivate
Description: If set to 1, the event will be disabled after the output function is executed. The event is not deleted, and it may be enabled again using the EnableEvent API function. If set to 0, the event remains enabled after the output
function is executed.

Data member: unsigned char setOffState
Description: If set to 1, the user memory bit will be set to 0 when the input function is FALSE (i.e. when the event is not triggered), in addition to the user memory bit being set to 1 when the input function is TRUE (i.e. when the event
is triggered). Once the user memory bit is set to 0 this way, this event output function will not be set it to 0 again until the input function becomes TRUE and then FALSE again (so the user memory bit may be overwritten by other
functions). If the invert parameter is set to 1, the user memory bit will be set to 1 when the input function is FALSE and set to 0 when the input function is TRUE. If this parameter is set to 0, the user memory bit will only be set when
the event is triggered.
