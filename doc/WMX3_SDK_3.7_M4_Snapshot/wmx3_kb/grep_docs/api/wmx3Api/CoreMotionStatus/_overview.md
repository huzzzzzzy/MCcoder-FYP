# wmx3Api::CoreMotionStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionStatus
- CoreMotionStatus
- invalidLicenseError
- engineState
- numOfInterrupts
- cycleTimeMilliseconds
- cycleCounter
- emergencyStop
- emergencyStopLevel
- axesStatus

Source pages:
- classwmx3_api_1_1_core_motion_status.html
- classwmx3_api_1_1_core_motion_status.html

Qualified members:
- wmx3Api::CoreMotionStatus::invalidLicenseError :: bool invalidLicenseError
- wmx3Api::CoreMotionStatus::engineState :: EngineState::T engineState
- wmx3Api::CoreMotionStatus::numOfInterrupts :: int numOfInterrupts
- wmx3Api::CoreMotionStatus::emergencyStop :: bool emergencyStop
- wmx3Api::CoreMotionStatus::emergencyStopLevel :: EStopLevel::T emergencyStopLevel

## Overview

This class contains system status data. See System Status for a description of each status.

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

Data member: bool emergencyStop
Description: See Emergency Stop .

Data member: EStopLevel::T emergencyStopLevel
Description: See Emergency Stop Level .

Data member: CoreMotionAxisStatus axesStatus [ constants::maxAxes ]
Description: See Axis Status .
