#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask139(CoreMotion& coreMotion) {
    constexpr int axis = 30;
    constexpr double targets[] = {-310.0, 100.0, -40.0, 0.0};

    Motion::PosCommand command{};
    command.axis = axis;
    command.profile.type = ProfileType::TrapezoidalMAT;
    command.profile.velocity = 10020.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.movingAverageTimeMilliseconds = 50.0;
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
