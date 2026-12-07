#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// ConstantDec derives its acceleration from the target and the requested
// boundary velocities, so no velocity, acceleration, or deceleration is set.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask144(CoreMotion& coreMotion) {
    constexpr int axis = 0;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = 10.0;
    command.profile.type = ProfileType::ConstantDec;
    command.profile.startingVelocity = 100.0;
    command.profile.endVelocity = 0.0;

    const int result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
