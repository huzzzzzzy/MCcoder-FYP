# wmx3Api::AdvSync::ECAMClutchOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::ECAMClutchOptions
- ECAMClutchOptions
- AdvSync_ECAMClutchOptions
- AdvSync::ECAMClutchOptions
- type
- simpleCatchUpVelocity
- simpleCatchUpAcc

Source pages:
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_clutch_options.html
- classwmx3_api_1_1_adv_sync_1_1_e_c_a_m_clutch_options.html

Qualified members:
- wmx3Api::AdvSync::ECAMClutchOptions::type :: ECAMClutchType::T type
- wmx3Api::AdvSync::ECAMClutchOptions::simpleCatchUpVelocity :: double simpleCatchUpVelocity
- wmx3Api::AdvSync::ECAMClutchOptions::simpleCatchUpAcc :: double simpleCatchUpAcc

## Overview

This class contains E-CAM clutch options. The E-CAM clutch determines how the slave axis synchronizes with the master axis when E-CAM is started.

## Data members

Data member: ECAMClutchType::T type
Description: The type of E-CAM clutch to use.

Data member: double simpleCatchUpVelocity
Description: The velocity to use to catch up to the E-CAM table master-slave curve. This value is only used for the SimpleCatchUp E-CAM clutch type.

Data member: double simpleCatchUpAcc
Description: The acceleration and deceleration to use to catch up to the E-CAM table master-slave curve. This value is only used for the SimpleCatchUp E-CAM clutch type.
