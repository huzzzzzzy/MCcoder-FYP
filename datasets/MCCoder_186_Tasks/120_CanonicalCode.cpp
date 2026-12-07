#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// WMX3 3.6u1 has no ProfileType::Cosine enumerator. Its documented native
// sinusoidal motion profile is ProfileType::Sin, which is used as the direct
// smooth trigonometric-profile equivalent requested by the task.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask120(CoreMotion& coreMotion) {
    constexpr int axis = 7;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = 550.0;
    command.profile.type = ProfileType::Sin;
    command.profile.velocity = 100000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 20000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    const int startResult = coreMotion.motion->StartPos(&command);
    if (startResult != 0) {
        return startResult;
    }
    return coreMotion.motion->Wait(axis);
}
