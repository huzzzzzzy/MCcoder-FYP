#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask133(CoreMotion& coreMotion) {
    constexpr int axis = 3;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = 310.0;
    command.profile.type = ProfileType::ParabolicVelocity;
    command.profile.velocity = 1000.0;
    command.profile.accTimeMilliseconds = 50.0;
    command.profile.decTimeMilliseconds = 50.0;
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
