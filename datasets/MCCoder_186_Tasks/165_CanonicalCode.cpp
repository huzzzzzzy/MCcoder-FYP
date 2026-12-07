#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Executes the three requested absolute moves sequentially with the same
// JerkLimitedSCurve profile.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask165(CoreMotion& coreMotion) {
    constexpr int axis = 11;
    constexpr double targets[] = {110.0, -99.0, 0.0};

    Motion::PosCommand command{};
    command.axis = axis;
    command.profile.type = ProfileType::JerkLimitedSCurve;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.jerkAcc = 1000.0;
    command.profile.jerkDec = 1000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    for (const double target : targets) {
        command.target = target;
        int result = coreMotion.motion->StartPos(&command);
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
