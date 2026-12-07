# wmx3Api::Motion::WaitCondition

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::Motion
Manual version: 3.6u1

Aliases:
- wmx3Api::Motion::WaitCondition
- WaitCondition
- Motion_WaitCondition
- Motion::WaitCondition
- waitConditionType
- axisCount
- axis
- eventID

Source pages:
- classwmx3_api_1_1_motion_1_1_wait_condition.html
- classwmx3_api_1_1_motion_1_1_wait_condition.html

Qualified members:
- wmx3Api::Motion::WaitCondition::waitConditionType :: WaitConditionType::T waitConditionType
- wmx3Api::Motion::WaitCondition::axisCount :: int axisCount
- wmx3Api::Motion::WaitCondition::eventID :: unsigned int eventID

## Overview

This class describes a wait condition.

## Data members

Data member: WaitConditionType::T waitConditionType
Description: The type of wait condition.

Data member: int axisCount
Description: The number of axes of the wait condition. This value is used by the AxisIdle , MotionStarted , and MotionStartedOverrideReady wait types.

Data member: int axis [ constants::maxAxes ]
Description: An array containing the axis numbers of the axes of the wait condition. The first axisCount indices of this array are read. This value is used by the AxisIdle , MotionStarted , and MotionStartedOverrideReady wait types.

Data member: unsigned int eventID
Description: The event ID of the event of the wait condition. This value is used by the Event wait type.
