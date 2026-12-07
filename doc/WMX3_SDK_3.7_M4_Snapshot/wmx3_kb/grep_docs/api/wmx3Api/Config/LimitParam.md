# wmx3Api::Config::LimitParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::LimitParam
- LimitParam
- Config_LimitParam
- Config::LimitParam
- lsType
- positiveLSType
- negativeLSType
- invertPositiveLSPolarity
- invertNegativeLSPolarity
- nearLSType
- nearPositiveLSType
- nearNegativeLSType
- nearPositiveLSByte
- nearPositiveLSBit
- invertNearPositiveLSPolarity
- nearNegativeLSByte
- nearNegativeLSBit
- invertNearNegativeLSPolarity
- externalLSType
- externalPositiveLSType
- externalNegativeLSType
- externalPositiveLSByte
- externalPositiveLSBit
- invertExternalPositiveLSPolarity
- externalNegativeLSByte
- externalNegativeLSBit
- invertExternalNegativeLSPolarity
- softLimitType
- positiveSoftLimitType
- negativeSoftLimitType
- softLimitPositivePos
- softLimitNegativePos
- lsDec
- lsSlowDec
- allLSDuringHoming
- lsDirection

Source pages:
- classwmx3_api_1_1_config_1_1_limit_param.html
- classwmx3_api_1_1_config_1_1_limit_param.html

Qualified members:
- wmx3Api::Config::LimitParam::lsType :: LimitSwitchType::T lsType
- wmx3Api::Config::LimitParam::positiveLSType :: LimitSwitchType::T positiveLSType
- wmx3Api::Config::LimitParam::negativeLSType :: LimitSwitchType::T negativeLSType
- wmx3Api::Config::LimitParam::invertPositiveLSPolarity :: bool invertPositiveLSPolarity
- wmx3Api::Config::LimitParam::invertNegativeLSPolarity :: bool invertNegativeLSPolarity
- wmx3Api::Config::LimitParam::nearLSType :: LimitSwitchType::T nearLSType
- wmx3Api::Config::LimitParam::nearPositiveLSType :: LimitSwitchType::T nearPositiveLSType
- wmx3Api::Config::LimitParam::nearNegativeLSType :: LimitSwitchType::T nearNegativeLSType
- wmx3Api::Config::LimitParam::nearPositiveLSByte :: int nearPositiveLSByte
- wmx3Api::Config::LimitParam::nearPositiveLSBit :: int nearPositiveLSBit
- wmx3Api::Config::LimitParam::invertNearPositiveLSPolarity :: bool invertNearPositiveLSPolarity
- wmx3Api::Config::LimitParam::nearNegativeLSByte :: int nearNegativeLSByte
- wmx3Api::Config::LimitParam::nearNegativeLSBit :: int nearNegativeLSBit
- wmx3Api::Config::LimitParam::invertNearNegativeLSPolarity :: bool invertNearNegativeLSPolarity
- wmx3Api::Config::LimitParam::externalLSType :: LimitSwitchType::T externalLSType
- wmx3Api::Config::LimitParam::externalPositiveLSType :: LimitSwitchType::T externalPositiveLSType
- wmx3Api::Config::LimitParam::externalNegativeLSType :: LimitSwitchType::T externalNegativeLSType
- wmx3Api::Config::LimitParam::externalPositiveLSByte :: int externalPositiveLSByte
- wmx3Api::Config::LimitParam::externalPositiveLSBit :: int externalPositiveLSBit
- wmx3Api::Config::LimitParam::invertExternalPositiveLSPolarity :: bool invertExternalPositiveLSPolarity
- wmx3Api::Config::LimitParam::externalNegativeLSByte :: int externalNegativeLSByte
- wmx3Api::Config::LimitParam::externalNegativeLSBit :: int externalNegativeLSBit
- wmx3Api::Config::LimitParam::invertExternalNegativeLSPolarity :: bool invertExternalNegativeLSPolarity
- wmx3Api::Config::LimitParam::softLimitType :: LimitSwitchType::T softLimitType
- wmx3Api::Config::LimitParam::positiveSoftLimitType :: LimitSwitchType::T positiveSoftLimitType
- wmx3Api::Config::LimitParam::negativeSoftLimitType :: LimitSwitchType::T negativeSoftLimitType
- wmx3Api::Config::LimitParam::softLimitPositivePos :: double softLimitPositivePos
- wmx3Api::Config::LimitParam::softLimitNegativePos :: double softLimitNegativePos
- wmx3Api::Config::LimitParam::lsDec :: double lsDec
- wmx3Api::Config::LimitParam::lsSlowDec :: double lsSlowDec
- wmx3Api::Config::LimitParam::allLSDuringHoming :: bool allLSDuringHoming
- wmx3Api::Config::LimitParam::lsDirection :: LimitSwitchDirection::T lsDirection

## Overview

This class contains limit parameters of an axis. See Limit Parameters for a description of each parameter.

## Data members

Data member: LimitSwitchType::T lsType
Description: See LS Type .

Data member: LimitSwitchType::T positiveLSType
Description: See Positive LS Type .

Data member: LimitSwitchType::T negativeLSType
Description: See Negative LS Type .

Data member: bool invertPositiveLSPolarity
Description: See Invert Positive LS Polarity .

Data member: bool invertNegativeLSPolarity
Description: See Invert Negative LS Polarity .

Data member: LimitSwitchType::T nearLSType
Description: See Near LS Type .

Data member: LimitSwitchType::T nearPositiveLSType
Description: See Near Positive LS Type .

Data member: LimitSwitchType::T nearNegativeLSType
Description: See Near Negative LS Type .

Data member: int nearPositiveLSByte
Description: See Near Positive LS Byte .

Data member: int nearPositiveLSBit
Description: See Near Positive LS Bit .

Data member: bool invertNearPositiveLSPolarity
Description: See Invert Near Positive LS Polarity .

Data member: int nearNegativeLSByte
Description: See Near Negative LS Byte .

Data member: int nearNegativeLSBit
Description: See Near Negative LS Bit .

Data member: bool invertNearNegativeLSPolarity
Description: See Invert Near Negative LS Polarity .

Data member: LimitSwitchType::T externalLSType
Description: See External LS Type .

Data member: LimitSwitchType::T externalPositiveLSType
Description: See External Positive LS Type .

Data member: LimitSwitchType::T externalNegativeLSType
Description: See External Negative LS Type .

Data member: int externalPositiveLSByte
Description: See External Positive LS Byte .

Data member: int externalPositiveLSBit
Description: See External Positive LS Bit .

Data member: bool invertExternalPositiveLSPolarity
Description: See Invert External Positive LS Polarity .

Data member: int externalNegativeLSByte
Description: See External Negative LS Byte .

Data member: int externalNegativeLSBit
Description: See External Negative LS Bit .

Data member: bool invertExternalNegativeLSPolarity
Description: See Invert External Negative LS Polarity .

Data member: LimitSwitchType::T softLimitType
Description: See Soft Limit Type .

Data member: LimitSwitchType::T positiveSoftLimitType
Description: See Positive Soft Limit Type .

Data member: LimitSwitchType::T negativeSoftLimitType
Description: See Negative Soft Limit Type .

Data member: double softLimitPositivePos
Description: See Soft Limit Positive Pos .

Data member: double softLimitNegativePos
Description: See Soft Limit Negative Pos .

Data member: double lsDec
Description: See LS Dec .

Data member: double lsSlowDec
Description: See LS Slow Dec .

Data member: bool allLSDuringHoming
Description: See All LS During Homing .

Data member: LimitSwitchDirection::T lsDirection
Description: See LS Direction .
