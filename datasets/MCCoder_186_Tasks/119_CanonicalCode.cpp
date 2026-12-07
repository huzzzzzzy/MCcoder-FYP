#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

int RunCanonicalTask119(CoreMotion& coreMotion) {
    constexpr int axis = 3;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = 10.0;
    command.profile.type = ProfileType::TimeAccAdvancedS;
    command.profile.velocity = 12000.0;
    command.profile.accTimeMilliseconds = 50.0;
    command.profile.decTimeMilliseconds = 50.0;
    command.profile.jerkAccRatio = 1.0;
    command.profile.jerkDecRatio = 0.5;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    const int startResult = coreMotion.motion->StartPos(&command);
    if (startResult != 0) {
        return startResult;
    }
    return coreMotion.motion->Wait(axis);
}
