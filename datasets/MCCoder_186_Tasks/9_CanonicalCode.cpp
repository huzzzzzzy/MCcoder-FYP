#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask9(CoreMotion& coreMotion, bool x) {
    constexpr int axis = 9;
    constexpr double defaultAcceleration = 10000.0;

    Motion::PosCommand posCommand{};
    posCommand.axis = axis;
    posCommand.target = x ? 70.0 : -70.0;
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.profile.velocity = 1200.0;
    posCommand.profile.acc = defaultAcceleration;
    posCommand.profile.dec = defaultAcceleration;
    posCommand.profile.startingVelocity = 0.0;
    posCommand.profile.endVelocity = 0.0;

    const int startResult = coreMotion.motion->StartMov(&posCommand);
    if (startResult != 0) {
        return startResult;
    }

    return coreMotion.motion->Wait(axis);
}
