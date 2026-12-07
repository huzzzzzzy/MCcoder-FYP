#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Uses the task-specified 5000 ms deceleration time.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask129(CoreMotion& coreMotion) {
    constexpr int axis = 9;

    Motion::PosCommand command{};
    command.axis = axis;
    command.profile.type = ProfileType::TimeAccParabolic;
    command.profile.velocity = 1000.0;
    command.profile.accTimeMilliseconds = 50.0;
    command.profile.decTimeMilliseconds = 5000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    constexpr double targets[] = {-911.0, 911.0, 168.0, 0.0};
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
