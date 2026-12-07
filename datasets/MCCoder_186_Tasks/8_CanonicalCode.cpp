#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask8(CoreMotion& coreMotion) {
    constexpr int axis = 8;
    constexpr double defaultAcceleration = 10000.0;
    constexpr double distances[] = {
        60.0, -30.0, 20.0, -30.0, 20.0, -30.0, 20.0, -30.0};

    Motion::PosCommand posCommand{};
    posCommand.axis = axis;
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.profile.velocity = 1400.0;
    posCommand.profile.acc = defaultAcceleration;
    posCommand.profile.dec = defaultAcceleration;
    posCommand.profile.startingVelocity = 0.0;
    posCommand.profile.endVelocity = 0.0;

    for (const double distance : distances) {
        posCommand.target = distance;

        int result = coreMotion.motion->StartMov(&posCommand);
        if (result != 0) {
            return result;
        }

        result = coreMotion.motion->Wait(axis);
        if (result != 0) {
            return result;
        }
    }

    return 0;
}
