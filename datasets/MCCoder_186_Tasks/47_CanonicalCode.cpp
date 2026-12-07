#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Use a velocity of 1000 axis units per second. Start the motion from rest
// and finish at zero velocity.

// Returns immediately after submitting all commands, as explicitly required
// by the task; therefore this function intentionally performs no Wait call.

int RunCanonicalTask47(CoreMotion& coreMotion) {
    constexpr int axis = 7;
    constexpr double targets[] = {50.0, -50.0, 100.0, -100.0};

    Motion::PosCommand command{};
    command.axis = axis;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    for (const double target : targets) {
        command.target = target;
        const int result = coreMotion.motion->StartPos(&command);
        if (result != 0) {
            return result;
        }
    }

    return 0;
}
