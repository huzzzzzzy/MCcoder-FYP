#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask168(CoreMotion& coreMotion) {
    Motion::PosCommand command{};
    command.axis = 9;
    command.target = -910.0;
    command.profile.type = ProfileType::TimeAccParabolic;
    command.profile.velocity = 1000.0;
    command.profile.accTimeMilliseconds = 50.0;
    command.profile.decTimeMilliseconds = 50.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(command.axis);
}
