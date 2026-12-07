#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 1000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask49(CoreMotion& coreMotion) {
    constexpr int axis = 9;

    Motion::PosCommand firstCommand{};
    firstCommand.axis = axis;
    firstCommand.target = 180.0;
    firstCommand.profile.type = ProfileType::Trapezoidal;
    firstCommand.profile.velocity = 30.0;
    firstCommand.profile.acc = 1000.0;
    firstCommand.profile.dec = 1000.0;
    firstCommand.profile.startingVelocity = 0.0;
    firstCommand.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&firstCommand);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand triggeredCommand{};

    Trigger triggeredCommandTrigger{};
    triggeredCommand.axis = axis;
    triggeredCommand.target = 180.0;
    triggeredCommand.profile = firstCommand.profile;
    triggeredCommandTrigger.triggerAxis = axis;
    triggeredCommandTrigger.triggerType = TriggerType::CompletedTime;
    triggeredCommandTrigger.triggerValue = 700.0;
    triggeredCommand.SetTrigger(triggeredCommandTrigger);

    Motion::WaitCondition overrideReady{};
    overrideReady.waitConditionType =
        Motion::WaitConditionType::MotionStartedOverrideReady;
    overrideReady.axisCount = 1;
    overrideReady.axis[0] = axis;

    constexpr double velocities[] = {60.0, 90.0, 60.0, 30.0};
    for (unsigned int index = 0; index < 4; ++index) {
        triggeredCommand.profile.velocity = velocities[index];
        result = coreMotion.motion->StartPos(&triggeredCommand);
        if (result != 0) {
            return result;
        }

        if (index + 1 < 4) {
            result = coreMotion.motion->Wait(&overrideReady);
            if (result != 0) {
                return result;
            }
        }
    }

    return coreMotion.motion->Wait(axis);
}
