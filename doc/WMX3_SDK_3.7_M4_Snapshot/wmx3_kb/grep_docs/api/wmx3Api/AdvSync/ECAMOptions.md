# wmx3Api::AdvSync::ECAMOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::ECAMOptions
- ECAMOptions
- AdvSync_ECAMOptions
- AdvSync::ECAMOptions
- type
- source
- clutch

Source pages:
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_options.html
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_options.html

Qualified members:
- wmx3Api::AdvSync::ECAMOptions::type :: ECAMType::T type
- wmx3Api::AdvSync::ECAMOptions::source :: ECAMSourceOptions source
- wmx3Api::AdvSync::ECAMOptions::clutch :: ECAMClutchOptions clutch

## Overview

This class contains E-CAM options, including the E-CAM clutch options.

## Data members

Data member: ECAMType::T type
Description: The type of E-CAM to use.

Data member: ECAMSourceOptions source
Description: The E-CAM source options to use. The source options determine the source of the master input that is used to calculate the slave command position from the E-CAM table.

Data member: ECAMClutchOptions clutch
Description: The E-CAM clutch options to use. The clutch options determine how the slave axis initially synchronizes with the master axis when E-CAM control is started.
