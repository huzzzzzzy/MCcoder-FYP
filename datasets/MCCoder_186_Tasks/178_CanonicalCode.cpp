#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Start the motion from rest and finish at zero
// velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask178(CoreMotion& coreMotion) {
    constexpr int axis = 8;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = 180.0;
    command.profile.type = ProfileType::JerkRatioFixedVelocityT;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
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
