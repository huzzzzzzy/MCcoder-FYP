# wmx3Api::PMMotionStatus

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: type
Owner: wmx3Api

Aliases:
- wmx3Api::PMMotionStatus
- PMMotionStatus
- invalidLicenseError
- engineState
- numOfInterrupts
- cycleTimeMilliseconds
- cycleCounter
- axesStatus

Source pages:
- classwmx3_api_1_1_p_m_motion_status.html
- classwmx3_api_1_1_p_m_motion_status.html

Qualified members:
- wmx3Api::PMMotionStatus::invalidLicenseError :: bool invalidLicenseError
- wmx3Api::PMMotionStatus::engineState :: EngineState::T engineState
- wmx3Api::PMMotionStatus::numOfInterrupts :: int numOfInterrupts

## Overview

This class contains PM motion system status data.

## Data members

Data member: bool invalidLicenseError
Description: See Invalid License Error .

Data member: EngineState::T engineState
Description: See Engine State .

Data member: int numOfInterrupts
Description: See Number of Interrupts .

Data member: double cycleTimeMilliseconds [ constants::maxInterrupts ]
Description: See Cycle Time Milliseconds .

Data member: long long cycleCounter [ constants::maxInterrupts ]
Description: See Cycle Counter .

Data member: PMMotionAxisStatus axesStatus [ constants::maxPMAxes ]
Description: The status data of each PM motion axis.
