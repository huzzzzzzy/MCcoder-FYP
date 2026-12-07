#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.

// Uses a zero-remaining-time trigger so the second command replaces the first
// at its target while preserving the requested 800-unit boundary velocity.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask104(CoreMotion& coreMotion) {
    constexpr int axis = 2;

    Motion::PosCommand firstCommand{};
    firstCommand.axis = axis;
    firstCommand.target = 80.0;
    firstCommand.profile.type = ProfileType::Trapezoidal;
    firstCommand.profile.velocity = 900.0;
    firstCommand.profile.acc = 10000.0;
    firstCommand.profile.dec = 10000.0;
    firstCommand.profile.startingVelocity = 0.0;
    firstCommand.profile.endVelocity = 800.0;

    int result = coreMotion.motion->StartPos(&firstCommand);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand secondCommand{};

    Trigger secondCommandTrigger{};
    secondCommand.axis = axis;
    secondCommand.target = 100.0;
    secondCommand.profile = firstCommand.profile;
    secondCommand.profile.startingVelocity = 800.0;
    secondCommand.profile.endVelocity = 0.0;
    secondCommandTrigger.triggerAxis = axis;
    secondCommandTrigger.triggerType = TriggerType::RemainingTime;
    secondCommandTrigger.triggerValue = 0.0;
    secondCommand.SetTrigger(secondCommandTrigger);

    result = coreMotion.motion->StartPos(&secondCommand);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
