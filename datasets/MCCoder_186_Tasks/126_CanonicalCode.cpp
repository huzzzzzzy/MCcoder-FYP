#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// WMX3 expects acceleration and deceleration as non-negative magnitudes; the
// negative motion direction is determined by the target position.
int RunCanonicalTask126(CoreMotion& coreMotion) {
    constexpr int axis = 6;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = -90.0;
    command.profile.type = ProfileType::JerkLimitedAdvancedS;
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
