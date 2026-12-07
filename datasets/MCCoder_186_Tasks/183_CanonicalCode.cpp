#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// WMX3 derives the move direction from the target position and expects the
// profile velocity to be a positive magnitude; target -200 sets the direction.
int RunCanonicalTask183(CoreMotion& coreMotion) {
    constexpr int axis = 0;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = -200.0;
    command.profile.type = ProfileType::JerkLimited;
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
