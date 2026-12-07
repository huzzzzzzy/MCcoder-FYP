#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: The acceleration and deceleration are both
// 10000 axis units per second squared. Use 5000 axis units per second as the
// second velocity. Start the motion from rest and finish at zero velocity.

// TwoVelocityTrapezoidal requires a second velocity. Returns 0 on success,
// otherwise a native WMX3 error code.

int RunCanonicalTask118(CoreMotion& coreMotion) {
    constexpr int axis = 4;
    constexpr double targets[] = {-10.0, 10.0, -10.0, 0.0};

    Motion::PosCommand command{};
    command.axis = axis;
    command.profile.type = ProfileType::TwoVelocityTrapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;
    command.profile.secondVelocity = 5000.0;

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
