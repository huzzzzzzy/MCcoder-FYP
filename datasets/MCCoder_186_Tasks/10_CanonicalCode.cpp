#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// The caller supplies i because the task defines the loop in terms of that
// variable; its final value is preserved through the reference parameter.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask10(CoreMotion& coreMotion, int& i) {
    constexpr int axis = 10;
    constexpr double defaultAcceleration = 10000.0;

    Motion::PosCommand posCommand{};
    posCommand.axis = axis;
    posCommand.target = 13.3;
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.profile.velocity = 1333.0;
    posCommand.profile.acc = defaultAcceleration;
    posCommand.profile.dec = defaultAcceleration;
    posCommand.profile.startingVelocity = 0.0;
    posCommand.profile.endVelocity = 0.0;

    while (i < 3) {
        int result = coreMotion.motion->StartMov(&posCommand);
        if (result != 0) {
            return result;
        }

        result = coreMotion.motion->Wait(axis);
        if (result != 0) {
            return result;
        }

        ++i;
    }

    return 0;
}
