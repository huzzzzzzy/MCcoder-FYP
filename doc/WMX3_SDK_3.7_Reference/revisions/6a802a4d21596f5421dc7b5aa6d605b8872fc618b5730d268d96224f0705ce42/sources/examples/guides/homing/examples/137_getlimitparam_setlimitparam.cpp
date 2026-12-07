

// Write C++ code to set the Limit parameters for Axis 0. Set‘LS Type’to None,‘Positive LS Type’to None,‘Negative LS Type’to None,‘Invert Positive LS Polarity’to FALSE,‘Invert Negative LS Polarity’to FALSE,‘Near LS Type’to None,‘Near Positive LS Type’to None,‘Near Negative LS Type’to None,‘Near Positive LS Byte’to 0,‘Near Positive LS Bit’to 0,‘Invert Near Positive LS Polarity’to False,‘Near Negative LS Byte’to 0,‘Near Negative LS Bit’to 0,‘Invert Near Negative LS Polarity’to False,‘External LS Type’to None,‘External Positive LS Type’to None,‘External Negative LS Type’to None,‘External Positive LS Byte’to 0,‘Near Positive LS Bit’to 0,‘Invert External Positive LS Polarity’to False,‘External Positive LS Byte’to 0,‘External Negative LS Bit’to 0,‘Invert External Negative LS Polarity’to False,‘Soft Limit Type’to None,‘Positive Soft Limit Type’to None,‘Negative Soft Limit Type’to None,‘Soft Limit Positive Pos’to 0,‘Soft Limit Negative Pos’to 0,‘LS Dec’to 10000,‘LS Slow Dec’to 10000,‘All LS During Homing 'to 10000,‘LS Direction’to Normal.

const int axis = 0;
Config::LimitParam limitParam{};
int ret = Wmx3Lib_cm.config->GetLimitParam(axis, &limitParam);
if (ret != 0) {
    std::cerr << "GetLimitParam error code is " << ret << '\n';
    return;
}

const auto noLimitAction = Config::LimitSwitchType::None;
limitParam.lsType = noLimitAction;
limitParam.positiveLSType = noLimitAction;
limitParam.negativeLSType = noLimitAction;
limitParam.invertPositiveLSPolarity = false;
limitParam.invertNegativeLSPolarity = false;
limitParam.nearLSType = noLimitAction;
limitParam.nearPositiveLSType = noLimitAction;
limitParam.nearNegativeLSType = noLimitAction;
limitParam.nearPositiveLSByte = 0;
limitParam.nearPositiveLSBit = 0;
limitParam.invertNearPositiveLSPolarity = false;
limitParam.nearNegativeLSByte = 0;
limitParam.nearNegativeLSBit = 0;
limitParam.invertNearNegativeLSPolarity = false;
limitParam.externalLSType = noLimitAction;
limitParam.externalPositiveLSType = noLimitAction;
limitParam.externalNegativeLSType = noLimitAction;
limitParam.externalPositiveLSByte = 0;
limitParam.externalPositiveLSBit = 0;
limitParam.invertExternalPositiveLSPolarity = false;
limitParam.externalNegativeLSByte = 0;
limitParam.externalNegativeLSBit = 0;
limitParam.invertExternalNegativeLSPolarity = false;
limitParam.softLimitType = noLimitAction;
limitParam.positiveSoftLimitType = noLimitAction;
limitParam.negativeSoftLimitType = noLimitAction;
limitParam.softLimitPositivePos = 0;
limitParam.softLimitNegativePos = 0;
limitParam.lsDec = 10000;
limitParam.lsSlowDec = 10000;
// Source correction: All LS During Homing is a bool in the native API, not a numeric deceleration.
limitParam.allLSDuringHoming = false;
limitParam.lsDirection = Config::LimitSwitchDirection::Normal;

Config::LimitParam limitParamError{};
ret = Wmx3Lib_cm.config->SetLimitParam(axis, &limitParam, &limitParamError);
if (ret != 0) {
    std::cerr << "SetLimitParam error code is " << ret << '\n';
    return;
}

