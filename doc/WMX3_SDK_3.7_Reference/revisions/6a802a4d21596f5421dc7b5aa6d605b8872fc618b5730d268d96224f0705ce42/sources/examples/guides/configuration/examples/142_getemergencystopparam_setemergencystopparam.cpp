

// Write C++ code to set the Emergency Stop parameters for Axis 0. Set‘E-Stop Dec’to 100000,‘Enable E-Stop Signal’to FALSE,‘E-Stop Signal Source’to Input,‘E-Stop Signal Level’to Level1,‘Invert E-Stop Signal Polarity’to FALSE,‘E-Stop Signal Byte Address’to 0,‘E-Stop Signal Bit Address’to 0,‘Enable E-Stop Status Signal’to FALSE,‘E-Stop Status Signal Destination’to FALSE,‘Invert E-Stop Status Signal Polarity’to FALSE,‘E-Stop Status Signal Byte Address’to 0,‘E-Stop Status Signal Bit Address’to 0,‘E-Stop Level 1 Type’to Dec.

const int axis = 0;
Config::EmergencyStopParam emergencyStopParam{};
int ret = Wmx3Lib_cm.config->GetEmergencyStopParam(&emergencyStopParam);
if (ret != 0) {
    std::cerr << "GetEmergencyStopParam error code is " << ret << '\n';
    return;
}

emergencyStopParam.eStopDec[axis] = 100000;
emergencyStopParam.enableEStopSignal = false;
emergencyStopParam.eStopSignalSource = Config::EStopSignalSource::Input;
emergencyStopParam.eStopSignalLevel = EStopLevel::Level1;
emergencyStopParam.invertEStopSignalPolarity = false;
emergencyStopParam.eStopSignalByteAddress = 0;
emergencyStopParam.eStopSignalBitAddress = 0;
emergencyStopParam.enableEStopStatusSignal = false;
// Source correction: this native field is an enum, not a bool; Output is the I/O destination.
emergencyStopParam.eStopStatusSignalDestination =
    Config::EStopStatusSignalDestination::Output;
emergencyStopParam.invertEStopStatusSignalPolarity = false;
emergencyStopParam.eStopStatusSignalByteAddress = 0;
emergencyStopParam.eStopStatusSignalBitAddress = 0;
emergencyStopParam.eStopLevel1Type = Config::EStopLevel1Type::Dec;

Config::EmergencyStopParam emergencyStopParamError{};
ret = Wmx3Lib_cm.config->SetEmergencyStopParam(
    &emergencyStopParam, &emergencyStopParamError);
if (ret != 0) {
    std::cerr << "SetEmergencyStopParam error code is " << ret << '\n';
    return;
}

