# wmx3Api::InterruptData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::InterruptData
- InterruptData
- numOfAxes
- cycleTimeMicroseconds
- cycleCounter

Source pages:
- classwmx3_api_1_1_interrupt_data.html
- classwmx3_api_1_1_interrupt_data.html

Qualified members:
- wmx3Api::InterruptData::numOfAxes :: int numOfAxes
- wmx3Api::InterruptData::cycleTimeMicroseconds :: int cycleTimeMicroseconds
- wmx3Api::InterruptData::cycleCounter :: long long cycleCounter

## Overview

This class contains interrupt data.

## Data members

Data member: int numOfAxes
Description: The number of axes that are processed by this interrupt.

Data member: int cycleTimeMicroseconds
Description: The time between each communication cycle of this interrupt in units of microseconds.

Data member: long long cycleCounter
Description: The elapsed number of communication cycles for this interrupt since communication was last started.
