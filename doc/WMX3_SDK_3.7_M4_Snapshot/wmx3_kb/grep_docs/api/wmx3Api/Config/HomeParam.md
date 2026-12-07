# wmx3Api::Config::HomeParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::HomeParam
- HomeParam
- Config_HomeParam
- Config::HomeParam
- homeType
- homeDirection
- homingVelocitySlow
- homingVelocitySlowAcc
- homingVelocitySlowDec
- homingVelocityFast
- homingVelocityFastAcc
- homingVelocityFastDec
- homingReverseDistance
- homeShiftVelocity
- homeShiftAcc
- homeShiftDec
- homeShiftDistance
- invertHSPolarity
- multipleZPulse
- roundPosCmdAfterHoming
- pauseMode
- maxHSOnAtStartReverseDistance
- maxLSReverseDistance
- zPulseDistanceCheck
- homePosition
- gantryHomingUseSlaveHS
- gantryHomingUseSlaveLS
- gantryHomingUseSlaveZPulse
- gantryHomingUseSlaveTouchProbe
- gantryHomingUseSlaveMechanicalEnd
- gantryHomingRetainSyncOffset
- immediateStopAtLS
- mechanicalEndDetectionPosDiff
- mechanicalEndDetectionTimeMilliseconds
- mechanicalEndDetectionIgnoreLS
- mechanicalEndDetectionFirstTorqueLimit
- mechanicalEndDetectionSecondTorqueLimit
- openLoopHoming
- clearHomeDoneOnServoOff
- clearHomeDoneOnCommStop

Source pages:
- classwmx3_api_1_1_config_1_1_home_param.html
- classwmx3_api_1_1_config_1_1_home_param.html

Qualified members:
- wmx3Api::Config::HomeParam::homeType :: HomeType::T homeType
- wmx3Api::Config::HomeParam::homeDirection :: HomeDirection::T homeDirection
- wmx3Api::Config::HomeParam::homingVelocitySlow :: double homingVelocitySlow
- wmx3Api::Config::HomeParam::homingVelocitySlowAcc :: double homingVelocitySlowAcc
- wmx3Api::Config::HomeParam::homingVelocitySlowDec :: double homingVelocitySlowDec
- wmx3Api::Config::HomeParam::homingVelocityFast :: double homingVelocityFast
- wmx3Api::Config::HomeParam::homingVelocityFastAcc :: double homingVelocityFastAcc
- wmx3Api::Config::HomeParam::homingVelocityFastDec :: double homingVelocityFastDec
- wmx3Api::Config::HomeParam::homingReverseDistance :: double homingReverseDistance
- wmx3Api::Config::HomeParam::homeShiftVelocity :: double homeShiftVelocity
- wmx3Api::Config::HomeParam::homeShiftAcc :: double homeShiftAcc
- wmx3Api::Config::HomeParam::homeShiftDec :: double homeShiftDec
- wmx3Api::Config::HomeParam::homeShiftDistance :: double homeShiftDistance
- wmx3Api::Config::HomeParam::invertHSPolarity :: bool invertHSPolarity
- wmx3Api::Config::HomeParam::multipleZPulse :: unsigned int multipleZPulse
- wmx3Api::Config::HomeParam::roundPosCmdAfterHoming :: bool roundPosCmdAfterHoming
- wmx3Api::Config::HomeParam::pauseMode :: bool pauseMode
- wmx3Api::Config::HomeParam::maxHSOnAtStartReverseDistance :: double maxHSOnAtStartReverseDistance
- wmx3Api::Config::HomeParam::maxLSReverseDistance :: double maxLSReverseDistance
- wmx3Api::Config::HomeParam::zPulseDistanceCheck :: unsigned int zPulseDistanceCheck
- wmx3Api::Config::HomeParam::homePosition :: double homePosition
- wmx3Api::Config::HomeParam::gantryHomingUseSlaveHS :: bool gantryHomingUseSlaveHS
- wmx3Api::Config::HomeParam::gantryHomingUseSlaveLS :: bool gantryHomingUseSlaveLS
- wmx3Api::Config::HomeParam::gantryHomingUseSlaveZPulse :: bool gantryHomingUseSlaveZPulse
- wmx3Api::Config::HomeParam::gantryHomingUseSlaveTouchProbe :: bool gantryHomingUseSlaveTouchProbe
- wmx3Api::Config::HomeParam::gantryHomingUseSlaveMechanicalEnd :: bool gantryHomingUseSlaveMechanicalEnd
- wmx3Api::Config::HomeParam::gantryHomingRetainSyncOffset :: bool gantryHomingRetainSyncOffset
- wmx3Api::Config::HomeParam::immediateStopAtLS :: bool immediateStopAtLS
- wmx3Api::Config::HomeParam::mechanicalEndDetectionPosDiff :: double mechanicalEndDetectionPosDiff
- wmx3Api::Config::HomeParam::mechanicalEndDetectionTimeMilliseconds :: double mechanicalEndDetectionTimeMilliseconds
- wmx3Api::Config::HomeParam::mechanicalEndDetectionIgnoreLS :: bool mechanicalEndDetectionIgnoreLS
- wmx3Api::Config::HomeParam::mechanicalEndDetectionFirstTorqueLimit :: double mechanicalEndDetectionFirstTorqueLimit
- wmx3Api::Config::HomeParam::mechanicalEndDetectionSecondTorqueLimit :: double mechanicalEndDetectionSecondTorqueLimit
- wmx3Api::Config::HomeParam::openLoopHoming :: bool openLoopHoming
- wmx3Api::Config::HomeParam::clearHomeDoneOnServoOff :: bool clearHomeDoneOnServoOff
- wmx3Api::Config::HomeParam::clearHomeDoneOnCommStop :: bool clearHomeDoneOnCommStop

## Overview

This class contains home parameters of an axis. See Homing Parameters for a description of each parameter.

## Data members

Data member: HomeType::T homeType
Description: See Home Type .

Data member: HomeDirection::T homeDirection
Description: See Home Direction .

Data member: double homingVelocitySlow
Description: See Homing Velocity Slow .

Data member: double homingVelocitySlowAcc
Description: See Homing Velocity Slow Acc .

Data member: double homingVelocitySlowDec
Description: See Homing Velocity Slow Dec .

Data member: double homingVelocityFast
Description: See Homing Velocity Fast .

Data member: double homingVelocityFastAcc
Description: See Homing Velocity Fast Acc .

Data member: double homingVelocityFastDec
Description: See Homing Velocity Fast Dec .

Data member: double homingReverseDistance
Description: See Homing Reverse Distance .

Data member: double homeShiftVelocity
Description: See Home Shift Velocity .

Data member: double homeShiftAcc
Description: See Home Shift Acc .

Data member: double homeShiftDec
Description: See Home Shift Dec .

Data member: double homeShiftDistance
Description: See Home Shift Distance .

Data member: bool invertHSPolarity
Description: See Invert HS Polarity .

Data member: unsigned int multipleZPulse
Description: See Multiple Z-Pulse .

Data member: bool roundPosCmdAfterHoming
Description: See Round Pos Cmd After Homing .

Data member: bool pauseMode
Description: See Pause Mode .

Data member: double maxHSOnAtStartReverseDistance
Description: See Max HS On At Start Reverse Distance .

Data member: double maxLSReverseDistance
Description: See Max LS Reverse Distance .

Data member: unsigned int zPulseDistanceCheck
Description: See Z-Pulse Distance Check .

Data member: double homePosition
Description: See Home Position .

Data member: bool gantryHomingUseSlaveHS
Description: See Gantry Homing Use Slave HS .

Data member: bool gantryHomingUseSlaveLS
Description: See Gantry Homing Use Slave LS .

Data member: bool gantryHomingUseSlaveZPulse
Description: See Gantry Homing Use Slave Z-Pulse .

Data member: bool gantryHomingUseSlaveTouchProbe
Description: See Gantry Homing Use Slave Touch Probe .

Data member: bool gantryHomingUseSlaveMechanicalEnd
Description: See Gantry Homing Use Slave Mechanical End .

Data member: bool gantryHomingRetainSyncOffset
Description: See Gantry Homing Retain Sync Offset .

Data member: bool immediateStopAtLS
Description: See Immediate Stop at LS .

Data member: double mechanicalEndDetectionPosDiff
Description: See Mechanical End Detection Pos Diff .

Data member: double mechanicalEndDetectionTimeMilliseconds
Description: See Mechanical End Detection Time Milliseconds .

Data member: bool mechanicalEndDetectionIgnoreLS
Description: See Mechanical End Detection Ignore LS .

Data member: double mechanicalEndDetectionFirstTorqueLimit
Description: See Mechanical End Detection First Torque Limit .

Data member: double mechanicalEndDetectionSecondTorqueLimit
Description: See Mechanical End Detection Second Torque Limit .

Data member: bool openLoopHoming
Description: See Open Loop Homing .

Data member: bool clearHomeDoneOnServoOff
Description: See Clear Home Done On Servo Off .

Data member: bool clearHomeDoneOnCommStop
Description: See Clear Home Done On Comm Stop .
