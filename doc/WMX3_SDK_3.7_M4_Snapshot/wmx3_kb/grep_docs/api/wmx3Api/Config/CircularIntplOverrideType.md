# wmx3Api::Config::CircularIntplOverrideType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::CircularIntplOverrideType
- CircularIntplOverrideType
- Config_CircularIntplOverrideType
- Config::CircularIntplOverrideType
- Blending
- FastBlending

Source pages:
- classwmx3_api_1_1_config_1_1_circular_intpl_override_type.html
- classwmx3_api_1_1_config_1_1_circular_intpl_override_type.html

Enum values:
- wmx3Api::Config::CircularIntplOverrideType::Blending
- wmx3Api::Config::CircularIntplOverrideType::FastBlending

## Overview

This enumerator class enumerates the circular interpolation override types. The circular interpolation override type determines the method by which a circular interpolation overrides another linear or circular interpolation.

## Enumerator documentation

Enumerator: wmx3Api::Config::CircularIntplOverrideType::Blending
Description: The motion from the two interpolations are blended.

Enumerator: wmx3Api::Config::CircularIntplOverrideType::FastBlending
Description: The original interpolation transitions to a stop motion, and is blended with the motion from the override interpolation.
