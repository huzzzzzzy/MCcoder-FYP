# wmx3Api::Config::EmergencyStopParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::EmergencyStopParam
- EmergencyStopParam
- Config_EmergencyStopParam
- Config::EmergencyStopParam
- eStopDec
- enableEStopSignal
- eStopSignalSource
- eStopSignalLevel
- invertEStopSignalPolarity
- eStopSignalByteAddress
- eStopSignalBitAddress
- enableEStopStatusSignal
- eStopStatusSignalDestination
- invertEStopStatusSignalPolarity
- eStopStatusSignalByteAddress
- eStopStatusSignalBitAddress
- eStopLevel1Type

Source pages:
- classwmx3_api_1_1_config_1_1_emergency_stop_param.html
- classwmx3_api_1_1_config_1_1_emergency_stop_param.html

Qualified members:
- wmx3Api::Config::EmergencyStopParam::enableEStopSignal :: bool enableEStopSignal
- wmx3Api::Config::EmergencyStopParam::eStopSignalSource :: EStopSignalSource::T eStopSignalSource
- wmx3Api::Config::EmergencyStopParam::eStopSignalLevel :: EStopLevel::T eStopSignalLevel
- wmx3Api::Config::EmergencyStopParam::invertEStopSignalPolarity :: bool invertEStopSignalPolarity
- wmx3Api::Config::EmergencyStopParam::eStopSignalByteAddress :: unsigned int eStopSignalByteAddress
- wmx3Api::Config::EmergencyStopParam::eStopSignalBitAddress :: unsigned char eStopSignalBitAddress
- wmx3Api::Config::EmergencyStopParam::enableEStopStatusSignal :: bool enableEStopStatusSignal
- wmx3Api::Config::EmergencyStopParam::eStopStatusSignalDestination :: EStopStatusSignalDestination::T eStopStatusSignalDestination
- wmx3Api::Config::EmergencyStopParam::invertEStopStatusSignalPolarity :: bool invertEStopStatusSignalPolarity
- wmx3Api::Config::EmergencyStopParam::eStopStatusSignalByteAddress :: unsigned int eStopStatusSignalByteAddress
- wmx3Api::Config::EmergencyStopParam::eStopStatusSignalBitAddress :: unsigned char eStopStatusSignalBitAddress
- wmx3Api::Config::EmergencyStopParam::eStopLevel1Type :: EStopLevel1Type::T eStopLevel1Type

## Overview

This class contains emergency stop parameters. See Emergency Stop Parameters for a description of each parameter.

## Data members

Data member: double eStopDec [ constants::maxAxes ]
Description: See E-Stop Dec .

Data member: bool enableEStopSignal
Description: See Enable E-Stop Signal .

Data member: EStopSignalSource::T eStopSignalSource
Description: See E-Stop Signal Source .

Data member: EStopLevel::T eStopSignalLevel
Description: See E-Stop Signal Level .

Data member: bool invertEStopSignalPolarity
Description: See Invert E-Stop Signal Polarity .

Data member: unsigned int eStopSignalByteAddress
Description: See E-Stop Signal Byte Address .

Data member: unsigned char eStopSignalBitAddress
Description: See E-Stop Signal Bit Address .

Data member: bool enableEStopStatusSignal
Description: See Enable E-Stop Status Signal .

Data member: EStopStatusSignalDestination::T eStopStatusSignalDestination
Description: See E-Stop Status Signal Destination .

Data member: bool invertEStopStatusSignalPolarity
Description: See Invert E-Stop Status Signal Polarity .

Data member: unsigned int eStopStatusSignalByteAddress
Description: See E-Stop Status Signal Byte Address .

Data member: unsigned char eStopStatusSignalBitAddress
Description: See E-Stop Status Signal Bit Address .

Data member: EStopLevel1Type::T eStopLevel1Type
Description: See E-Stop Level 1 Type .
