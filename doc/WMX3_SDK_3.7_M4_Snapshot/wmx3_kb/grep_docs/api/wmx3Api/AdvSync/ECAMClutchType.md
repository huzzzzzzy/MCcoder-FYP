# wmx3Api::AdvSync::ECAMClutchType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::ECAMClutchType
- ECAMClutchType
- AdvSync_ECAMClutchType
- AdvSync::ECAMClutchType
- C++ : None -> Python : PyNone
- None
- SimpleCatchUp

Source pages:
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_clutch_type.html
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_clutch_type.html

Enum values:
- wmx3Api::AdvSync::ECAMClutchType::None
- wmx3Api::AdvSync::ECAMClutchType::SimpleCatchUp

## Overview

This enumerator class enumerates the E-CAM clutch types.

## Enumerator documentation

Enumerator: wmx3Api::AdvSync::ECAMClutchType::None
Description: Immediately synchronize with the master axis. This may cause the slave axis to suddenly move depending on the E-CAM table, the master axis position, and the slave axis position when E-CAM is started.

Enumerator: wmx3Api::AdvSync::ECAMClutchType::SimpleCatchUp
Description: Catch up with the E-CAM table master-slave curve using a trapezoidal profile. The error between the slave axis command as calculated from the E-CAM table and the actual slave axis command is gradually reduced using a
trapezoidal profile. This prevents the slave axis from suddenly moving depending on the E-CAM table, the master axis position, and the slave axis position when E-CAM is started.
