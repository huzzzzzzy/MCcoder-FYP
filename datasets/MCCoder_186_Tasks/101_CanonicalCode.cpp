#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Use a velocity of 1000 axis units per second. Start the motion from rest
// and finish at zero velocity.

// Reads the whole-system Engine State and selects the requested Axis 1
// target. Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask101(CoreMotion& coreMotion) {
    constexpr int axis = 1;

    CoreMotionStatus status{};
    int result = coreMotion.GetStatus(&status);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = status.engineState == EngineState::Communicating
                         ? 111.1
                         : 0.1;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
