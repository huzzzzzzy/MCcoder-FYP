#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask4(CoreMotion& coreMotion, int XYZ) {
    constexpr int axis = 4;
    constexpr double defaultAcceleration = 10000.0;

    Motion::PosCommand posCommand{};
    posCommand.axis = axis;
    posCommand.target = XYZ == 0 ? 88.0 : 90.0;
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.profile.velocity = 1100.0;
    posCommand.profile.acc = defaultAcceleration;
    posCommand.profile.dec = defaultAcceleration;
    posCommand.profile.startingVelocity = 0.0;
    posCommand.profile.endVelocity = 0.0;

    const int startResult = coreMotion.motion->StartPos(&posCommand);
    if (startResult != 0) {
        return startResult;
    }

    return coreMotion.motion->Wait(axis);
}
