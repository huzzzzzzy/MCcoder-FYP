#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use equal acceleration and deceleration
// values of 10000 axis units per second squared. Start the motion from rest
// and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask3(CoreMotion& coreMotion) {
    constexpr int axis = 3;
    constexpr double defaultAcceleration = 10000.0;

    Motion::PosCommand posCommand{};
    posCommand.axis = axis;
    posCommand.target = 88.8;
    posCommand.profile.type = ProfileType::TrapezoidalMAT;
    posCommand.profile.velocity = 1200.0;
    posCommand.profile.acc = defaultAcceleration;
    posCommand.profile.dec = defaultAcceleration;
    posCommand.profile.movingAverageTimeMilliseconds = 50.0;
    posCommand.profile.startingVelocity = 0.0;
    posCommand.profile.endVelocity = 0.0;

    const int startResult = coreMotion.motion->StartPos(&posCommand);
    if (startResult != 0) {
        return startResult;
    }

    return coreMotion.motion->Wait(axis);
}
