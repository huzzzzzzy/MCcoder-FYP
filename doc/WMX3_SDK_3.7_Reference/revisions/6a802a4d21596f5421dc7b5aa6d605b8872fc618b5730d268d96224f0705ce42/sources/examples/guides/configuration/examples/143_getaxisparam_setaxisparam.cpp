

// Write C++ code to set the Axis parameters for Axis 0. Set‘Axis Command Mode’to Position,‘Gear Ratio Numerator’to 1,‘Gear Ratio Denominator’to 1,‘Single Turn Mode ’to FALSE,‘Single Turn Encoder Count’to 65536,‘Max Trq Limit’to 300,‘Negative Trq Limit ’to 300,‘Positive Trq Limit’to 300,‘Axis Unit’to 0,‘Axis Polarity’to 1,‘Max Motor Speed’to 3000,‘Absolute Encoder Mode’to FALSE,‘Absolute Encoder Home Offset’to 0,‘Encoder Range Mode’to FALSE,‘Encoder Range Low’to 0,‘Encoder Range High’to 0.

const int axis = 0;
Config::AxisParam axisParam{};
int ret = Wmx3Lib_cm.config->GetAxisParam(&axisParam);
if (ret != 0) {
    std::cerr << "GetAxisParam error code is " << ret << '\n';
    return;
}

// AxisParam contains one array entry per axis.
axisParam.axisCommandMode[axis] = AxisCommandMode::Position;
axisParam.gearRatioNumerator[axis] = 1;
axisParam.gearRatioDenominator[axis] = 1;
axisParam.singleTurnMode[axis] = false;
axisParam.singleTurnEncoderCount[axis] = 65536;
axisParam.maxTrqLimit[axis] = 300;
axisParam.negativeTrqLimit[axis] = 300;
axisParam.positiveTrqLimit[axis] = 300;
axisParam.axisUnit[axis] = 0;
axisParam.axisPolarity[axis] = 1;
// Source correction: set Max Motor Speed instead of overwriting Axis Polarity.
axisParam.maxMotorSpeed[axis] = 3000;
axisParam.absoluteEncoderMode[axis] = false;
axisParam.absoluteEncoderHomeOffset[axis] = 0;
axisParam.encoderRangeMode[axis] = false;
axisParam.encoderRangeLow[axis] = 0;
axisParam.encoderRangeHigh[axis] = 0;

Config::AxisParam axisParamError{};
ret = Wmx3Lib_cm.config->SetAxisParam(&axisParam, &axisParamError);
if (ret != 0) {
    std::cerr << "SetAxisParam error code is " << ret << '\n';
    return;
}

