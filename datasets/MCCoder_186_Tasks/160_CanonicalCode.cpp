#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: The acceleration and deceleration are both
// 10000 axis units per second squared.

// WMX3 names the requested parabola-curve profile Parabolic. Returns 0 on
// success, otherwise a native WMX3 error code.

int RunCanonicalTask160(CoreMotion& coreMotion) {
    constexpr int axis = 15;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = -410.0;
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
