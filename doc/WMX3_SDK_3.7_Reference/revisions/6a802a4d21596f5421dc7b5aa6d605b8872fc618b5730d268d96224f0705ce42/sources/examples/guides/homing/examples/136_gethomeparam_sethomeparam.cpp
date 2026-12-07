

// Write C++ code to set the Homing parameters for Axis 0. Set‘Home Type’to CurrentPos,‘Home Direction’to Positive,‘Homing Velocity Slow’to 10000,‘Homing Velocity Slow Acc’to 10000,‘Homing Velocity Slow Dec’to 10000,‘Homing Velocity Fast’to 10000,‘Homing Velocity Fast Acc’to 10000,‘Homing Velocity Fast Dec’to 10000,‘Homing Reverse Distance’to 0,‘Home Shift Velocity’to 10000,‘Home Shift Acc’to 10000,‘Home Shift Dec’to 10000,‘Home Shift Distance’to 0,‘Invert HS Polarity ’to FALSE,‘Multiple Z-Pulse’to 0,‘Round Pos Cmd After Homing’to FALSE,‘Pause Mode’to FALSE,‘Max HS On At Start Reverse Distance’to 0,‘Max LS Reverse Distance’to 0,‘Z-Pulse Distance Check ’to 0,‘Home Position’to 0,‘Gantry Homing Use Slave HS’to FALSE,‘Gantry Homing Use Slave LS’to FALSE,‘Gantry Homing Use Slave Z-Pulse’to FALSE,‘Gantry Homing Use Slave Touch Probe’to FALSE,‘Gantry Homing Use Slave Mechanical End’to FALSE,‘Gantry Homing Retain Sync Offset’to FALSE,‘Immediate Stop at LS’to FALSE,‘Mechanical End Detection Pos Diff ’to 0,‘Mechanical End Detection Time Milliseconds’to 0,‘Mechanical End Detection Ignore LS’to FALSE,‘Mechanical End Detection First Torque Limit’to 0,‘Mechanical End Detection Second Torque Limit’to 0,‘Open Loop Homing’to FALSE,‘Clear Home Done On Servo Off’to FALSE,‘Clear Home Done On Comm Stop’to True.

const int axis = 0;
Config::HomeParam homeParam{};
int ret = Wmx3Lib_cm.config->GetHomeParam(axis, &homeParam);
if (ret != 0) {
    std::cerr << "GetHomeParam error code is " << ret << '\n';
    return;
}

homeParam.homeType = Config::HomeType::CurrentPos;
homeParam.homeDirection = Config::HomeDirection::Positive;
homeParam.homingVelocitySlow = 10000;
homeParam.homingVelocitySlowAcc = 10000;
homeParam.homingVelocitySlowDec = 10000;
homeParam.homingVelocityFast = 10000;
homeParam.homingVelocityFastAcc = 10000;
homeParam.homingVelocityFastDec = 10000;
homeParam.homingReverseDistance = 0;
homeParam.homeShiftVelocity = 10000;
homeParam.homeShiftAcc = 10000;
homeParam.homeShiftDec = 10000;
homeParam.homeShiftDistance = 0;
homeParam.invertHSPolarity = false;
homeParam.multipleZPulse = 0;
homeParam.roundPosCmdAfterHoming = false;
homeParam.pauseMode = false;
homeParam.maxHSOnAtStartReverseDistance = 0;
homeParam.maxLSReverseDistance = 0;
homeParam.zPulseDistanceCheck = 0;
homeParam.homePosition = 0;
homeParam.gantryHomingUseSlaveHS = false;
homeParam.gantryHomingUseSlaveLS = false;
homeParam.gantryHomingUseSlaveZPulse = false;
homeParam.gantryHomingUseSlaveTouchProbe = false;
homeParam.gantryHomingUseSlaveMechanicalEnd = false;
homeParam.gantryHomingRetainSyncOffset = false;
homeParam.immediateStopAtLS = false;
homeParam.mechanicalEndDetectionPosDiff = 0;
homeParam.mechanicalEndDetectionTimeMilliseconds = 0;
homeParam.mechanicalEndDetectionIgnoreLS = false;
homeParam.mechanicalEndDetectionFirstTorqueLimit = 0;
homeParam.mechanicalEndDetectionSecondTorqueLimit = 0;
homeParam.openLoopHoming = false;
homeParam.clearHomeDoneOnServoOff = false;
homeParam.clearHomeDoneOnCommStop = true;

Config::HomeParam homeParamError{};
ret = Wmx3Lib_cm.config->SetHomeParam(axis, &homeParam, &homeParamError);
if (ret != 0) {
    std::cerr << "SetHomeParam error code is " << ret << '\n';
    return;
}

