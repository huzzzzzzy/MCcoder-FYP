# wmx3Api::AdvSync::DancerControlStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvSync
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvSync::DancerControlStatus
- DancerControlStatus
- AdvSync_DancerControlStatus
- AdvSync::DancerControlStatus
- P
- I
- D
- inputValue
- iSamples
- dSamples

Source pages:
- classwmx3_api_1_1_adv_sync_1_1_dancer_control_status.html
- classwmx3_api_1_1_adv_sync_1_1_dancer_control_status.html

Qualified members:
- wmx3Api::AdvSync::DancerControlStatus::P :: double P
- wmx3Api::AdvSync::DancerControlStatus::I :: double I
- wmx3Api::AdvSync::DancerControlStatus::D :: double D
- wmx3Api::AdvSync::DancerControlStatus::inputValue :: double inputValue
- wmx3Api::AdvSync::DancerControlStatus::iSamples :: int iSamples
- wmx3Api::AdvSync::DancerControlStatus::dSamples :: int dSamples

## Overview

This class contains the status for dancer control.

## Data members

Data member: double P
Description: The value of P(t) for the current cycle.

Data member: double I
Description: The value of I(t) for the current cycle.

Data member: double D
Description: The value of D(t) for the current cycle.

Data member: double inputValue
Description: The value of the input for the current cycle.

Data member: int iSamples
Description: The number of integral samples collected. If the time to calculate the integral from is infinite, then this value will be 0.

Data member: int dSamples
Description: The number of derivative samples collected.
