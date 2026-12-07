#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask40(CoreMotion& coreMotion) {
    constexpr int axis = 0;
    constexpr double defaultAcceleration = 10000.0;

    Motion::PosCommand firstCommand{};
    firstCommand.axis = axis;
    firstCommand.target = -66.6;
    firstCommand.profile.type = ProfileType::Trapezoidal;
    firstCommand.profile.velocity = 600.0;
    firstCommand.profile.acc = defaultAcceleration;
    firstCommand.profile.dec = defaultAcceleration;
    firstCommand.profile.startingVelocity = 0.0;
    firstCommand.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&firstCommand);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand triggeredCommand{};

    Trigger triggeredCommandTrigger{};
    triggeredCommand.axis = axis;
    triggeredCommand.target = 66.6;
    triggeredCommand.profile.type = ProfileType::Trapezoidal;
    triggeredCommand.profile.velocity = 1000.0;
    triggeredCommand.profile.acc = defaultAcceleration;
    triggeredCommand.profile.dec = defaultAcceleration;
    triggeredCommand.profile.startingVelocity = 0.0;
    triggeredCommand.profile.endVelocity = 0.0;
    triggeredCommandTrigger.triggerAxis = axis;
    triggeredCommandTrigger.triggerType = TriggerType::RemainingTime;
    triggeredCommandTrigger.triggerValue = 100.0;
    triggeredCommand.SetTrigger(triggeredCommandTrigger);

    result = coreMotion.motion->StartPos(&triggeredCommand);
    if (result != 0) {
        return result;
    }

    return coreMotion.motion->Wait(axis);
}
