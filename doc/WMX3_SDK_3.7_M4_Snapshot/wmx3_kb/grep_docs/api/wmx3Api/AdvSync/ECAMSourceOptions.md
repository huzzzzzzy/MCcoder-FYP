# wmx3Api::AdvSync::ECAMSourceOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::ECAMSourceOptions
- ECAMSourceOptions
- AdvSync_ECAMSourceOptions
- AdvSync::ECAMSourceOptions
- type
- encoderByteAddress
- encoderSize

Source pages:
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_source_options.html
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_source_options.html

Qualified members:
- wmx3Api::AdvSync::ECAMSourceOptions::type :: ECAMSourceType::T type
- wmx3Api::AdvSync::ECAMSourceOptions::encoderByteAddress :: unsigned int encoderByteAddress
- wmx3Api::AdvSync::ECAMSourceOptions::encoderSize :: unsigned int encoderSize

## Overview

This class contains E-CAM source options. This determines the source of the master input that is used to calculate the slave command position from the E-CAM table.

## Data members

Data member: ECAMSourceType::T type
Description: The type of E-CAM source to use.

Data member: unsigned int encoderByteAddress
Description: The byte address of the I/O input segment to use for the master input. This parameter is only applicable for the EncoderInput source type.

Data member: unsigned int encoderSize
Description: The size of the I/O input segment to use for the master input, in units of bytes. This parameter must be 1, 2, 3, or 4. This parameter is only applicable for the EncoderInput source type.
