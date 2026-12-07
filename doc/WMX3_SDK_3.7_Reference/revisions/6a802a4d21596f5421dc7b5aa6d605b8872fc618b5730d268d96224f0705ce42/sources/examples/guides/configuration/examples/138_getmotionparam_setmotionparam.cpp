

// Write C++ code to set the Motion parameters for Axis 0. Set‘Quick Stop Dec’to 100000,‘Prohibit Overtravel’to ChangeDeceleration,‘Linear Intpl Override Type’to FastBlending,‘Linear Intpl Override Smooth Percent’to 30,‘Circular Intpl Override Type’to FALSE,‘Interrupted Intpl Use Quick Stop’to FALSE,‘Single Turn Reduce To Half Turn’to TRUE,‘Enable Global Starting Velocity’to FALSE,‘Global Starting Velocity ’to 0,‘Enable Global End Velocity’to FALSE,‘Enable Global End Velocity’to FALSE,‘ Global End Velocity’to 0,‘Enable Global Min Velocity’to FALSE,‘Global Min Velocity’to 0,‘Enable Global Moving Average Profile Time Milliseconds’to FALSE,‘Global Moving Average Profile Time Milliseconds’to 0,‘API Wait Until Motion Start’to TRUE,‘Linear Intpl Profile Calc Mode’to AxisLimit,

const int axis = 0;
Config::MotionParam motionParam{};
int ret = Wmx3Lib_cm.config->GetMotionParam(axis, &motionParam);
if (ret != 0) {
    std::cerr << "GetMotionParam error code is " << ret << '\n';
    return;
}

motionParam.quickStopDec = 100000;
motionParam.prohibitOvertravel = Config::ProhibitOvertravelType::ChangeDeceleration;
motionParam.linearIntplOverrideType = Config::LinearIntplOverrideType::FastBlending;
motionParam.linearIntplOverrideSmoothPercent = 30;
// Source correction: Circular Intpl Override Type is an enum with no false value.
motionParam.circularIntplOverrideType = Config::CircularIntplOverrideType::FastBlending;
motionParam.interruptedIntplUseQuickStop = false;
motionParam.singleTurnReduceToHalfTurn = true;
motionParam.enableGlobalStartingVelocity = false;
motionParam.globalStartingVelocity = 0;
motionParam.enableGlobalEndVelocity = false;
motionParam.globalEndVelocity = 0;
motionParam.enableGlobalMinVelocity = false;
motionParam.globalMinVelocity = 0;
motionParam.enableGlobalMovingAverageProfileTimeMilliseconds = false;
motionParam.globalMovingAverageProfileTimeMilliseconds = 0;
motionParam.apiWaitUntilMotionStart = true;
motionParam.linearIntplProfileCalcMode = Config::LinearIntplProfileCalcMode::AxisLimit;

Config::MotionParam motionParamError{};
ret = Wmx3Lib_cm.config->SetMotionParam(axis, &motionParam, &motionParamError);
if (ret != 0) {
    std::cerr << "SetMotionParam error code is " << ret << '\n';
    return;
}

