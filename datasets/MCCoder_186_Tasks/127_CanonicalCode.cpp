#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: The acceleration and deceleration are both
// 10000 axis units per second squared. The acceleration jerk limit and
// deceleration jerk limit are both 1000 axis units per second cubed. Start
// the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask127(CoreMotion& coreMotion) {
    constexpr int axis = 0;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = 130.0;
    command.profile.type = ProfileType::JerkLimitedFixedVelocityT;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.jerkAcc = 1000.0;
    command.profile.jerkDec = 1000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    const int result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
