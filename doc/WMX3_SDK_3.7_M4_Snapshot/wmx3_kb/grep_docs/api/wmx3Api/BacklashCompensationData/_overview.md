# wmx3Api::BacklashCompensationData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::BacklashCompensationData
- BacklashCompensationData
- enable
- offsetDirection
- backlashHigh
- backlashLow
- distanceHigh
- distanceLow

Source pages:
- classwmx3_api_1_1_backlash_compensation_data.html
- classwmx3_api_1_1_backlash_compensation_data.html

Qualified members:
- wmx3Api::BacklashCompensationData::enable :: int enable
- wmx3Api::BacklashCompensationData::offsetDirection :: char offsetDirection
- wmx3Api::BacklashCompensationData::backlashHigh :: double backlashHigh
- wmx3Api::BacklashCompensationData::backlashLow :: double backlashLow
- wmx3Api::BacklashCompensationData::distanceHigh :: double distanceHigh
- wmx3Api::BacklashCompensationData::distanceLow :: double distanceLow

## Overview

This class contains data for backlash compensation for an axis. Also see Parameters .

## Data members

Data member: int enable
Description: If 1, backlash compensation is enabled. If 0, backlash compensation is disabled.

Data member: char offsetDirection
Description: If 1, positive backlash compensation is applied. If -1, negative backlash compensation is applied.

Data member: double backlashHigh
Description: The maximum backlash compensation offset, in user units.

Data member: double backlashLow
Description: The minimum backlash compensation offset, in user units.

Data member: double distanceHigh
Description: The distance after reversing direction above which the maximum backlash compensation is applied, in user units.

Data member: double distanceLow
Description: The distance after reversing direction below which the minimum backlash compensation is applied, in user units.
