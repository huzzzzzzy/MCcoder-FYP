#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

int RunCanonicalTask152(CoreMotion& coreMotion) {
    constexpr int axis = 1;
    constexpr double targets[] = {
        10.0,
        -10.0,
        100.0,
        -100.0,
        0.0,
    };

    for (const double target : targets) {
        Motion::PosCommand command{};
        command.axis = axis;
        command.target = target;
        command.profile.type = ProfileType::TimeAccSCurve;
        command.profile.velocity = 1000.0;
        command.profile.accTimeMilliseconds = 50.0;
        command.profile.decTimeMilliseconds = 50.0;
        command.profile.startingVelocity = 0.0;
        command.profile.endVelocity = 0.0;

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
