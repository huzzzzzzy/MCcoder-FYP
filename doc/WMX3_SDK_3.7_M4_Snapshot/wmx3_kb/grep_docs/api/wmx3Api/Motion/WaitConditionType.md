# wmx3Api::Motion::WaitConditionType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::WaitConditionType
- WaitConditionType
- Motion_WaitConditionType
- Motion::WaitConditionType
- AxisIdle
- MotionStarted
- MotionStartedOverrideReady
- Event

Source pages:
- classwmx3_api_1_1_motion_1_1_wait_condition_type.html
- classwmx3_api_1_1_motion_1_1_wait_condition_type.html

Enum values:
- wmx3Api::Motion::WaitConditionType::AxisIdle
- wmx3Api::Motion::WaitConditionType::MotionStarted
- wmx3Api::Motion::WaitConditionType::MotionStartedOverrideReady
- wmx3Api::Motion::WaitConditionType::Event

## Overview

This enumerator class enumerates the types of wait conditions.

## Enumerator documentation

Enumerator: wmx3Api::Motion::WaitConditionType::AxisIdle
Description: Wait until the specified axes complete any motion commands they are executing and enter the Idle state. All specified axes must be in the Idle state at the same time for the wait condition to be satisfied.

Enumerator: wmx3Api::Motion::WaitConditionType::MotionStarted
Description: Wait until the specified axes are all executing motion or in Idle state. Axes that are executing trigger motion (including override trigger motion) will not satisfy the wait condition until the trigger condition is satisfied.

Enumerator: wmx3Api::Motion::WaitConditionType::MotionStartedOverrideReady
Description: Wait until the specified axes are all executing motion and also in overridable state or in Idle state. This wait condition is similar to the MotionStarted wait condition, but the wait condition will not be satisfied during the
smoothing or blending segment of a linear interpolation or circular interpolation, as the interpolation cannot be overridden at this time. The evaluation of this wait condition will be the same as the MotionStarted wait condition for axes
that are executing motion that do not support overrides.

Enumerator: wmx3Api::Motion::WaitConditionType::Event
Description: Wait until the specified event is triggered. A one-time event that is set to be automatically deleted or disabled after triggering will not satisfy this wait condition.
