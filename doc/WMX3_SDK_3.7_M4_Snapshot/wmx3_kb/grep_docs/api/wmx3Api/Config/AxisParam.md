# wmx3Api::Config::AxisParam

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::AxisParam
- AxisParam
- Config_AxisParam
- Config::AxisParam
- axisCommandMode
- gearRatioNumerator
- gearRatioDenominator
- singleTurnMode
- singleTurnEncoderCount
- maxTrqLimit
- negativeTrqLimit
- positiveTrqLimit
- axisUnit
- velocityFeedforwardGain
- axisPolarity
- maxMotorSpeed
- absoluteEncoderMode
- absoluteEncoderHomeOffset
- encoderRangeMode
- encoderRangeLow
- encoderRangeHigh

Source pages:
- classwmx3_api_1_1_config_1_1_axis_param.html
- classwmx3_api_1_1_config_1_1_axis_param.html

## Overview

This class contains parameters specific to an axis. See Axis Parameters for a description of each parameter.

## Data members

Data member: AxisCommandMode::T axisCommandMode [ constants::maxAxes ]
Description: See Axis Command Mode .

Data member: double gearRatioNumerator [ constants::maxAxes ]
Description: See Gear Ratio Numerator .

Data member: double gearRatioDenominator [ constants::maxAxes ]
Description: See Gear Ratio Denominator .

Data member: bool singleTurnMode [ constants::maxAxes ]
Description: See Single Turn Mode .

Data member: unsigned int singleTurnEncoderCount [ constants::maxAxes ]
Description: See Single Turn Encoder Count .

Data member: double maxTrqLimit [ constants::maxAxes ]
Description: See Max Trq Limit .

Data member: double negativeTrqLimit [ constants::maxAxes ]
Description: See Negative Trq Limit .

Data member: double positiveTrqLimit [ constants::maxAxes ]
Description: See Positive Trq Limit .

Data member: double axisUnit [ constants::maxAxes ]
Description: See Axis Unit .

Data member: double velocityFeedforwardGain [ constants::maxAxes ]
Description: See Velocity Feedforward Gain .

Data member: char axisPolarity [ constants::maxAxes ]
Description: See Axis Polarity .

Data member: double maxMotorSpeed [ constants::maxAxes ]
Description: See Max Motor Speed .

Data member: bool absoluteEncoderMode [ constants::maxAxes ]
Description: See Absolute Encoder Mode .

Data member: double absoluteEncoderHomeOffset [ constants::maxAxes ]
Description: See Absolute Encoder Home Offset .

Data member: bool encoderRangeMode [ constants::maxAxes ]
Description: See Encoder Range Mode .

Data member: int encoderRangeLow [ constants::maxAxes ]
Description: See Encoder Range Low .

Data member: int encoderRangeHigh [ constants::maxAxes ]
Description: See Encoder Range High .
