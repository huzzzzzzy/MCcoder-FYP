# wmx3Api::AdvMotion::PathIntplOutputType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplOutputType
- PathIntplOutputType
- AdvMotion_PathIntplOutputType
- AdvMotion::PathIntplOutputType
- Immediate
- RemainingTime
- CompletedTime
- RemainingDist
- CompletedDist
- DistanceRatio

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_output_type.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_output_type.html

Enum values:
- wmx3Api::AdvMotion::PathIntplOutputType::Immediate
- wmx3Api::AdvMotion::PathIntplOutputType::RemainingTime
- wmx3Api::AdvMotion::PathIntplOutputType::CompletedTime
- wmx3Api::AdvMotion::PathIntplOutputType::RemainingDist
- wmx3Api::AdvMotion::PathIntplOutputType::CompletedDist
- wmx3Api::AdvMotion::PathIntplOutputType::DistanceRatio

## Overview

This enumerator class enumerates the output types of outputs in a path interpolation.

## Enumerator documentation

Enumerator: wmx3Api::AdvMotion::PathIntplOutputType::Immediate
Description: The output will be set immediately after reaching the specified segment.

Enumerator: wmx3Api::AdvMotion::PathIntplOutputType::RemainingTime
Description: The output will be set when the time remaining until the end of the specified segment (in milliseconds) is less than the specified trigger value.

Enumerator: wmx3Api::AdvMotion::PathIntplOutputType::CompletedTime
Description: The output will be set when the time elapsed after the start of the specified segment (in milliseconds) is greater than the specified trigger value.

Enumerator: wmx3Api::AdvMotion::PathIntplOutputType::RemainingDist
Description: The output will be set when the distance remaining until the end of the specified segment (in user units) is less than the specified trigger value.

Enumerator: wmx3Api::AdvMotion::PathIntplOutputType::CompletedDist
Description: The output will be set when the distance completed after the start of the specified segment (in user units) is greater than the specified trigger value.

Enumerator: wmx3Api::AdvMotion::PathIntplOutputType::DistanceRatio
Description: The output will be set when the specified ratio (0-1) of the specified point has been traveled.
