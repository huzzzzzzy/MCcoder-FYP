# wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::SetOutputBit

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::SetOutputBit
- SetOutputBit
- AdvMotion_PathIntplLookaheadCommandPoint_Data_setOutputBit
- AdvMotion::PathIntplLookaheadCommandPoint::Data::SetOutputBit
- type
- triggerValue
- source
- byteAddress
- bitAddress
- value

Source pages:
- structwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_command_point_1_1_data_1_1_set_output_bit.html
- structwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_command_point_1_1_data_1_1_set_output_bit.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::SetOutputBit::type :: PathIntplOutputType::T type
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::SetOutputBit::triggerValue :: double triggerValue
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::SetOutputBit::source :: PathIntplOutputSource::T source
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::SetOutputBit::byteAddress :: unsigned int byteAddress
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::SetOutputBit::bitAddress :: unsigned char bitAddress
- wmx3Api::AdvMotion::PathIntplLookaheadCommandPoint::Data::SetOutputBit::value :: unsigned char value

## Overview

This structure contains arguments for the SetOutputBit segment type.

## Data members

Data member: PathIntplOutputType::T type
Description: The trigger condition of the output. Trigger conditions are evaluated during the execution of the next segment in the path that is not a SetOutputBit segment.

Data member: double triggerValue
Description: The time parameter for the RemainingTime and CompletedTime trigger conditions, or the distance parameter for the RemainingDist and CompletedDist trigger conditions, or the ratio parameter for the DistanceRatio trigger
condition.

Data member: PathIntplOutputSource::T source
Description: The source of the output to set when the trigger condition is satisfied.

Data member: unsigned int byteAddress
Description: The byte address of the output.

Data member: unsigned char bitAddress
Description: The bit address of the output.

Data member: unsigned char value
Description: The value (0 or 1) to set the output to.
