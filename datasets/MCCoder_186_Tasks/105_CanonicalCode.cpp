#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// Moves Axis 5 to 180, then performs five -10 relative moves. Returns 0 on
// success, otherwise a native WMX3 error code.

int RunCanonicalTask105(CoreMotion& coreMotion) {
    constexpr int axis = 5;

    Motion::PosCommand command{};
    command.axis = axis;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1100.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    command.target = 180.0;
    int result = coreMotion.motion->StartPos(&command);
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }

    command.target = -10.0;
    for (int move = 0; move < 5 && result == 0; ++move) {
        result = coreMotion.motion->StartMov(&command);
        if (result == 0) {
            result = coreMotion.motion->Wait(axis);
        }
    }
    return result;
}
