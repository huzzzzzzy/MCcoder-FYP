#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Use a velocity of 1000 axis units per second. Start the motion
// from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask45(CoreMotion& coreMotion) {
    constexpr int axis = 5;
    constexpr double distances[] = {50.0, -50.0, 100.0, -100.0};

    Motion::PosCommand command{};
    command.axis = axis;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    for (const double distance : distances) {
        command.target = distance;

        int result = coreMotion.motion->StartMov(&command);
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
