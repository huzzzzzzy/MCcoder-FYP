#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use equal acceleration and deceleration
// values of 10000 axis units per second squared. Use equal acceleration jerk
// ratio and deceleration jerk ratio values of 0.5. Start the motion from rest
// and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask147(CoreMotion& coreMotion) {
    constexpr int axis = 22;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = 120.0;
    command.profile.type = ProfileType::JerkRatioFixedVelocityS;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.jerkAccRatio = 0.5;
    command.profile.jerkDecRatio = 0.5;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    const int result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
