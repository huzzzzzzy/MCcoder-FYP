# wmx3Api::Config::LinearIntplOverrideType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::LinearIntplOverrideType
- LinearIntplOverrideType
- Config_LinearIntplOverrideType
- Config::LinearIntplOverrideType
- Smoothing
- Blending
- FastBlending

Source pages:
- classwmx3_api_1_1_config_1_1_linear_intpl_override_type.html
- classwmx3_api_1_1_config_1_1_linear_intpl_override_type.html

Enum values:
- wmx3Api::Config::LinearIntplOverrideType::Smoothing
- wmx3Api::Config::LinearIntplOverrideType::Blending
- wmx3Api::Config::LinearIntplOverrideType::FastBlending

## Overview

This enumerator class enumerates the linear interpolation override types. The linear interpolation override type determines the method by which a linear interpolation overrides another linear or circular interpolation.

## Enumerator documentation

Enumerator: wmx3Api::Config::LinearIntplOverrideType::Smoothing
Description: A smoothing segment will be inserted between the original and override interpolations.

Enumerator: wmx3Api::Config::LinearIntplOverrideType::Blending
Description: The motion from the two interpolations are blended.

Enumerator: wmx3Api::Config::LinearIntplOverrideType::FastBlending
Description: The original interpolation transitions to a stop motion, and is blended with the motion from the override interpolation.
