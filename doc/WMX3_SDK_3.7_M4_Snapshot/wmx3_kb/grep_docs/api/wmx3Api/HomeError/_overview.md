# wmx3Api::HomeError

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::HomeError
- HomeError
- NoError
- LSTriggered
- MaxLSRevDistanceTraveled
- MaxHSOnAtStartRevDistanceTraveled
- ZPulseDistanceCheckError

Source pages:
- classwmx3_api_1_1_home_error.html
- classwmx3_api_1_1_home_error.html

Enum values:
- wmx3Api::HomeError::NoError
- wmx3Api::HomeError::LSTriggered
- wmx3Api::HomeError::MaxLSRevDistanceTraveled
- wmx3Api::HomeError::MaxHSOnAtStartRevDistanceTraveled
- wmx3Api::HomeError::ZPulseDistanceCheckError

## Overview

This enumerator class enumerates the home errors encountered during homing. Also see Home Error .

## Enumerator documentation

Enumerator: wmx3Api::HomeError::NoError
Description: No home error has been encountered.

Enumerator: wmx3Api::HomeError::LSTriggered
Description: A limit switch was triggered during homing.

Enumerator: wmx3Api::HomeError::MaxLSRevDistanceTraveled
Description: The maximum "limit switch reverse distance" has been traveled.

Enumerator: wmx3Api::HomeError::MaxHSOnAtStartRevDistanceTraveled
Description: The maximum "home switch on at start reverse distance" has been traveled.

Enumerator: wmx3Api::HomeError::ZPulseDistanceCheckError
Description: The distance between Z-pulses (index pulses) was not equal to the specified value.
