# wmx3Api::AdvSync::ECAMType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::ECAMType
- ECAMType
- AdvSync_ECAMType
- AdvSync::ECAMType
- Normal
- Periodic
- Repeat

Source pages:
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_type.html
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_type.html

Enum values:
- wmx3Api::AdvSync::ECAMType::Normal
- wmx3Api::AdvSync::ECAMType::Periodic
- wmx3Api::AdvSync::ECAMType::Repeat

## Overview

This enumerator class enumerates the types of E-CAM, which determine certain characteristics of E-CAM. Also see E-CAM .

## Enumerator documentation

Enumerator: wmx3Api::AdvSync::ECAMType::Normal
Description: Operate E-CAM using the standard mode.

Enumerator: wmx3Api::AdvSync::ECAMType::Periodic
Description: The master-slave position curve will be repeated when the master axis moves outside the range defined in the E-CAM table.

Enumerator: wmx3Api::AdvSync::ECAMType::Repeat
Description: The master-slave position curve will be repeated while preserving the slave axis position when the master axis moves outside or wraps around the range defined in the E-CAM table.
