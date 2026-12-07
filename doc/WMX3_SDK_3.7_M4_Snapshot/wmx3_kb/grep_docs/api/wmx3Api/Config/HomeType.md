# wmx3Api::Config::HomeType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::HomeType
- HomeType
- Config_HomeType
- Config::HomeType
- CurrentPos
- ZPulse
- HS
- HSHS
- HSZPulse
- HSReverseZPulse
- HSOff
- HSOffZPulse
- HSOffReverseZPulse
- LSReverseZPulse
- NearLSReverseZPulse
- ExternalLSReverseZPulse
- TouchProbe
- HSTouchProbe
- LS
- NearLS
- ExternalLS
- MechanicalEndDetection
- MechanicalEndDetectionHS
- MechanicalEndDetectionLS
- MechanicalEndDetectionReverseZPulse

Source pages:
- classwmx3_api_1_1_config_1_1_home_type.html
- classwmx3_api_1_1_config_1_1_home_type.html

Enum values:
- wmx3Api::Config::HomeType::CurrentPos
- wmx3Api::Config::HomeType::ZPulse
- wmx3Api::Config::HomeType::HS
- wmx3Api::Config::HomeType::HSHS
- wmx3Api::Config::HomeType::HSZPulse
- wmx3Api::Config::HomeType::HSReverseZPulse
- wmx3Api::Config::HomeType::HSOff
- wmx3Api::Config::HomeType::HSOffZPulse
- wmx3Api::Config::HomeType::HSOffReverseZPulse
- wmx3Api::Config::HomeType::LSReverseZPulse
- wmx3Api::Config::HomeType::NearLSReverseZPulse
- wmx3Api::Config::HomeType::ExternalLSReverseZPulse
- wmx3Api::Config::HomeType::TouchProbe
- wmx3Api::Config::HomeType::HSTouchProbe
- wmx3Api::Config::HomeType::LS
- wmx3Api::Config::HomeType::NearLS
- wmx3Api::Config::HomeType::ExternalLS
- wmx3Api::Config::HomeType::MechanicalEndDetection
- wmx3Api::Config::HomeType::MechanicalEndDetectionHS
- wmx3Api::Config::HomeType::MechanicalEndDetectionLS
- wmx3Api::Config::HomeType::MechanicalEndDetectionReverseZPulse

## Overview

This enumerator class enumerates the home types. The home type determines the method by which the axis searches for the home position. Also see Homing for a more detailed description of each home type.

## Enumerator documentation

Enumerator: wmx3Api::Config::HomeType::CurrentPos
Description: The current feedback position of the axis is set as the home position.

Enumerator: wmx3Api::Config::HomeType::ZPulse
Description: The axis searches for the next Z-pulse (index pulse) in the homing direction.

Enumerator: wmx3Api::Config::HomeType::HS
Description: The axis searches for the home switch in the homing direction.

Enumerator: wmx3Api::Config::HomeType::HSHS
Description: The axis searches for the home switch, then reverses to clear the home switch, and then searches for the home switch again at a lower velocity.

Enumerator: wmx3Api::Config::HomeType::HSZPulse
Description: The axis searches for the home switch and the first Z-pulse after the rising edge of the home switch.

Enumerator: wmx3Api::Config::HomeType::HSReverseZPulse
Description: The axis searches for the home switch, and then reverses and searches for the first Z-pulse (index pulse) after the falling edge of the home switch in the reverse homing direction.

Enumerator: wmx3Api::Config::HomeType::HSOff
Description: The axis searches for the falling edge of the home switch.

Enumerator: wmx3Api::Config::HomeType::HSOffZPulse
Description: The axis searches for the falling edge of the home switch and the first Z-pulse (index pulse) after the falling edge of the home switch.

Enumerator: wmx3Api::Config::HomeType::HSOffReverseZPulse
Description: The axis searches for the falling edge of the home switch, and then reverses and searches for the first Z-pulse (index pulse) after the rising edge of the home switch in the reverse homing direction.

Enumerator: wmx3Api::Config::HomeType::LSReverseZPulse
Description: The axis searches for the limit switch, and then reverses and searches for the first Z-pulse (index pulse) after the falling edge of the limit switch in the reverse homing direction.

Enumerator: wmx3Api::Config::HomeType::NearLSReverseZPulse
Description: The axis searches for the near limit switch, and then reverses and searches for the first Z-pulse (index pulse) after the falling edge of the near limit switch in the reverse direction.

Enumerator: wmx3Api::Config::HomeType::ExternalLSReverseZPulse
Description: The axis searches for the external limit switch, and then reverses and searches for the first Z-pulse (index pulse) after the falling edge of the external limit switch in the reverse homing direction.

Enumerator: wmx3Api::Config::HomeType::TouchProbe
Description: The axis searches for the touch probe in the homing direction.

Enumerator: wmx3Api::Config::HomeType::HSTouchProbe
Description: The axis searches for the home switch, then reverses to clear the home switch, and then searches for the touch probe at a lower velocity.

Enumerator: wmx3Api::Config::HomeType::LS
Description: The axis searches for the limit switch in the homing direction.

Enumerator: wmx3Api::Config::HomeType::NearLS
Description: The axis searches for the near limit switch in the homing direction.

Enumerator: wmx3Api::Config::HomeType::ExternalLS
Description: The axis searches for the external limit switch in the homing direction.

Enumerator: wmx3Api::Config::HomeType::MechanicalEndDetection
Description: The axis searches for the mechanical end. The mechanical end is detected by finding the feedback position where the difference between the command position and feedback position exceed a specified value.

Enumerator: wmx3Api::Config::HomeType::MechanicalEndDetectionHS
Description: The axis searches for the mechanical end and the home switch. The mechanical end is detected by finding the feedback position where the difference between the command position and feedback position exceed a specified value. The
mechanical end will only be detected while the home switch is on.

Enumerator: wmx3Api::Config::HomeType::MechanicalEndDetectionLS
Description: The axis searches for the mechanical end and the limit switch. The mechanical end is detected by finding the feedback position where the difference between the command position and feedback position exceed a specified value.
The mechanical end will only be detected while the limit switch is on.

Enumerator: wmx3Api::Config::HomeType::MechanicalEndDetectionReverseZPulse
Description: The axis searches for the mechanical end, and then reverses and searches for the first Z-pulse (index pulse) in the reverse direction of the mechanical end. The mechanical end is detected by finding the feedback position where
the difference between the command position and feedback position exceed a specified value.
