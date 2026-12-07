# wmx3Api::AdvSync::ECAMSourceType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::ECAMSourceType
- ECAMSourceType
- AdvSync_ECAMSourceType
- AdvSync::ECAMSourceType
- MasterCommandPos
- MasterFeedbackPos
- EncoderInput

Source pages:
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_source_type.html
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_source_type.html

Enum values:
- wmx3Api::AdvSync::ECAMSourceType::MasterCommandPos
- wmx3Api::AdvSync::ECAMSourceType::MasterFeedbackPos
- wmx3Api::AdvSync::ECAMSourceType::EncoderInput

## Overview

This enumerator class enumerates the sources of the E-CAM master input.

## Enumerator documentation

Enumerator: wmx3Api::AdvSync::ECAMSourceType::MasterCommandPos
Description: The master input is the command position of the master axis.

Enumerator: wmx3Api::AdvSync::ECAMSourceType::MasterFeedbackPos
Description: The master input is the feedback position of the master axis.

Enumerator: wmx3Api::AdvSync::ECAMSourceType::EncoderInput
Description: The master input is a segment of the I/O input. The address and size of the I/O input are set with the encoderByteAddress and encoderSize parameters. When this type is selected, the masterAxis value is ignored. When this type
is selected, the E-CAM type is usually set to Repeat so that the slave axis does not move suddenly when the master axis wraps around the encoder range.
