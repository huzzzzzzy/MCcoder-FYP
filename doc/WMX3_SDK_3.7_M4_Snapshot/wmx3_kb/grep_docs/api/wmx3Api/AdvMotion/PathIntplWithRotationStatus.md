# wmx3Api::AdvMotion::PathIntplWithRotationStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplWithRotationStatus
- PathIntplWithRotationStatus
- AdvMotion_PathIntplWithRotationStatus
- AdvMotion::PathIntplWithRotationStatus
- state
- freeBuffer
- executedBuffer
- maxBuffer
- totalBuffer
- executedCommandCount
- totalCommandCount
- pos
- totalDist

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_with_rotation_status.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_with_rotation_status.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplWithRotationStatus::state :: PathIntplWithRotationState::T state
- wmx3Api::AdvMotion::PathIntplWithRotationStatus::freeBuffer :: unsigned int freeBuffer
- wmx3Api::AdvMotion::PathIntplWithRotationStatus::executedBuffer :: unsigned int executedBuffer
- wmx3Api::AdvMotion::PathIntplWithRotationStatus::maxBuffer :: unsigned int maxBuffer
- wmx3Api::AdvMotion::PathIntplWithRotationStatus::totalBuffer :: unsigned int totalBuffer
- wmx3Api::AdvMotion::PathIntplWithRotationStatus::executedCommandCount :: unsigned int executedCommandCount
- wmx3Api::AdvMotion::PathIntplWithRotationStatus::totalCommandCount :: unsigned int totalCommandCount
- wmx3Api::AdvMotion::PathIntplWithRotationStatus::pos :: double pos
- wmx3Api::AdvMotion::PathIntplWithRotationStatus::totalDist :: double totalDist

## Overview

This class contains status data for a path interpolation with rotation channel.

## Data members

Data member: PathIntplWithRotationState::T state
Description: The state of the path interpolation with rotation channel.

Data member: unsigned int freeBuffer
Description: The number of additional point data that can be stored in the buffer memory. Buffer memory is allocated with the CreatePathIntplWithRotationBuffer function. Each segment in the path occupies one point in the buffer memory, and
auto smoothing segments inserted between linear interpolations also each occupy one point in the buffer memory.

Data member: unsigned int executedBuffer
Description: The number of point data that have been executed at the current position in the path.

Data member: unsigned int maxBuffer
Description: The total number of point data that can be stored in the buffer memory. This status counts buffer memory that is both occupied and unoccupied by point data.

Data member: unsigned int totalBuffer
Description: The number of point data that is stored in the buffer memory. This status is equal to maxBuffer - freeBuffer .

Data member: unsigned int executedCommandCount
Description: The number of command segments that have been executed at the current position in the path. Command segments are added to the path with the AddPathIntplWithRotationCommand function. Auto smoothing segments inserted between
linear interpolations are not counted.

Data member: unsigned int totalCommandCount
Description: The total number of command segments that are stored in the buffer memory.

Data member: double pos
Description: The distance along the path between the current position and the start of the path. The units are in user units of the X and Y axes.

Data member: double totalDist
Description: The total distance along the path between the start of the path and the end of the path. This distance may change with the addition of auto smoothing segments. The units are in user units of the X and Y axes.
