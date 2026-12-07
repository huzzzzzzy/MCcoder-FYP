# wmx3Api::TriggerType

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::TriggerType
- TriggerType
- RemainingTime
- RemainingDistance
- SameTimeCompletion
- CompletedTime
- CompletedDistance
- StaggeredTimeCompletion
- StaggeredDistanceCompletion
- DistanceToTarget
- AxisIdle

Source pages:
- classwmx3_api_1_1_trigger_type.html
- classwmx3_api_1_1_trigger_type.html
- classwmx3_api_1_1_trigger_type.html

Enum values:
- wmx3Api::TriggerType::RemainingTime
- wmx3Api::TriggerType::RemainingDistance
- wmx3Api::TriggerType::SameTimeCompletion
- wmx3Api::TriggerType::CompletedTime
- wmx3Api::TriggerType::CompletedDistance
- wmx3Api::TriggerType::StaggeredTimeCompletion
- wmx3Api::TriggerType::StaggeredDistanceCompletion
- wmx3Api::TriggerType::DistanceToTarget
- wmx3Api::TriggerType::AxisIdle

## Overview

This enumerator class enumerates the trigger types for triggered motion.

## Enumerator documentation

Part: 1/2

Enumerator: wmx3Api::TriggerType::RemainingTime
Description: The triggered motion will start when the remaining time of another motion reaches a particular value. This trigger type requires a trigger axis and a trigger value to be specified. The trigger axis may be the same as the axis
commanded by the triggered motion, or it may be another axis. When the motion that is currently being executed by the trigger axis has a remaining time of trigger value or less, the triggered motion will start. The trigger value is
specified in units of milliseconds. If the trigger axis is not executing motion at the time that the triggered motion is commanded, the triggered motion will start immediately. See also Remaining Time

Enumerator: wmx3Api::TriggerType::RemainingDistance
Description: The triggered motion will start when the remaining distance of another motion reaches a particular value. This trigger type requires a trigger axis and a trigger value to be specified. The trigger axis may be the same as the
axis commanded by the triggered motion, or it may be another axis. When the motion that is currently being executed by the trigger axis has a remaining distance of trigger value or less, the triggered motion will start. The remaining
distance is the distance between the current position of an axis and the target position of the motion that it is currently executing. The trigger value is specified in user units. If the trigger axis is not executing motion at the time
that the triggered motion is commanded, the triggered motion will start immediately. See also Remaining Distance

Enumerator: wmx3Api::TriggerType::SameTimeCompletion
Description: The triggered motion will start at the timing that causes it to complete at the same time as another motion. This trigger type requires a trigger axis to be specified. This trigger type is only useful if the trigger axis is not
the same as the axis commanded by the triggered motion. The triggered motion will start at a timing that causes it to complete at the same time as the motion that is currently being executed by the trigger axis . If the motion commanded
executed by the trigger axis requires less time to complete than the triggered motion (or if the trigger axis is idle), the triggered motion will start immediately. There is a restriction for this trigger type in which the triggered motion
will only start if the axis commanded by the triggered motion is not in motion. If the axis commanded by the triggered motion is in motion when the triggered motion is commanded, the triggered motion will wait until that motion completes
before it begins to evaluate the condition for starting the triggered motion. If the trigger axis is set equal to the axis commanded by the triggered motion, the triggered motion will start after that axis completes the motion it is
currently executing and becomes idle. See also Same Time Completion

Enumerator: wmx3Api::TriggerType::CompletedTime
Description: The triggered motion will start when the elapsed time of another motion reaches a particular value. This trigger type requires a trigger axis and a trigger value to be specified. The trigger axis may be the same as the axis
commanded by the triggered motion, or it may be another axis. When the motion that is currently being executed by the trigger axis has an elapsed time of trigger value or more, the triggered motion will start. The trigger value is specified
in units of milliseconds. If the trigger axis is not executing motion at the time that the triggered motion is commanded, the triggered motion will start immediately. See also Completed Time

Enumerator: wmx3Api::TriggerType::CompletedDistance
Description: The triggered motion will start when the completed distance of another motion reaches a particular value. This trigger type requires a trigger axis and a trigger value to be specified. The trigger axis may be the same as the
axis commanded by the triggered motion, or it may be another axis. When the motion that is currently being executed by the trigger axis has a completed distance of trigger value or more, the triggered motion will start. The completed
distance is the distance between the current position of an axis and the position at which the motion that it is currently executing was started. The trigger value is specified in user units. If the trigger axis is not executing motion at
the time that the triggered motion is commanded, the triggered motion will start immediately. See also Completed Distance

Part: 2/2

Enumerator: wmx3Api::TriggerType::StaggeredTimeCompletion
Description: The triggered motion will start at a timing that causes it to complete a particular amount of time after another motion completes. This trigger type requires a trigger axis and a trigger value to be specified. This trigger type
is only useful if the trigger axis is not the same as the axis commanded by the triggered motion. The triggered motion will start at a timing that causes it to complete trigger value time after the motion that is currently being executed by
the trigger axis completes. If no such timing exists in the future, the triggered motion will start immediately. The trigger value is specified in units of milliseconds. If the triggered motion has not started when the motion command
executed by the trigger axis completes, the triggered motion will start regardless of the trigger value (this might occur if the triggered motion takes less time to execute than the specified trigger value ). There is a restriction for this
trigger type in which the triggered motion will only start if the axis commanded by the triggered motion is not in motion. If the axis commanded by the triggered motion is in motion when the triggered motion is commanded, the triggered
motion will wait until that motion completes before it begins to evaluate the condition for starting the triggered motion. If the trigger axis is set equal to the axis commanded by the triggered motion, the triggered motion will start after
that axis completes the motion it is currently executing and becomes idle. See also Staggered Time Completion

Enumerator: wmx3Api::TriggerType::StaggeredDistanceCompletion
Description: The triggered motion will start at a timing that causes it to have a particular amount of remaining distance when another motion completes. This trigger type requires a trigger axis and a trigger value to be specified. This
trigger type is only useful if the trigger axis is not the same as the axis commanded by the triggered motion. The triggered motion will start at a timing that causes it to have trigger value distance remaining when the motion that is
currently being executed by the trigger axis completes. If no such timing exists in the future, the triggered motion will start immediately. The trigger value is specified in user units. If the triggered motion has not started when the
motion command executed by the trigger axis completes, the triggered motion will start regardless of the trigger value (this might occur if the distance to the target position of the triggered motion is less than the specified trigger value
). There is a restriction for this trigger type in which the triggered motion will only start if the axis commanded by the triggered motion is not in motion. If the axis commanded by the triggered motion is in motion when the triggered
motion is commanded, the triggered motion will wait until that motion completes before it begins to evaluate the condition for starting the triggered motion. If the trigger axis is set equal to the axis commanded by the triggered motion,
the triggered motion will start after that axes completes the motion it is currently executing and becomes idle. See also Staggered Distance Completion

Enumerator: wmx3Api::TriggerType::DistanceToTarget
Description: The triggered motion will start when the distance from the current position to the target position of another motion reaches a particular value. This trigger type requires a trigger axis and a trigger value to be specified. The
trigger axis may be the same as the axis commanded by the triggered motion, or it may be another axis. When the motion that is currently being executed by the trigger axis has a distance to target of trigger value or less, the triggered
motion will start. The trigger value is specified in user units. If the trigger axis is not executing motion at the time that the triggered motion is commanded, the triggered motion will start immediately. See also Distance to Target

Enumerator: wmx3Api::TriggerType::AxisIdle
Description: The triggered motion will start when the trigger axis is in Idle operation state. This trigger type requires a trigger axis to be specified. The trigger axis may be the same as the axis commanded by the triggered motion, or it
may be another axis. If the trigger axis is in Idle operation state at the time that the triggered motion is commanded, the triggered motion will start immediately. If the trigger axis is the same as the axis commanded by the triggered
motion, the trigger motion is started when the axis is not executing any motion command. The trigger motion will start even though it is not in Idle operation state. See also Other Trigger Types
