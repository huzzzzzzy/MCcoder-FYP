#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Executes the requested parabolic-profile absolute move.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask186(CoreMotion& coreMotion) {
    constexpr int axis = 5;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = 10.0;
    command.profile.type = ProfileType::Parabolic;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    const int result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
