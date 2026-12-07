#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Apply 10000 axis units per second squared
// during both acceleration and deceleration. Use 5000 axis units per second
// as the second velocity. Start the motion from rest and finish at zero
// velocity.

// TwoVelocitySCurve requires a second velocity and acceleration values.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask185(CoreMotion& coreMotion) {
    Motion::PosCommand command{};
    command.profile.type = ProfileType::TwoVelocitySCurve;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;
    command.profile.secondVelocity = 5000.0;

    command.axis = 3;
    command.target = 33.0;
    int result = coreMotion.motion->StartPos(&command);
    if (result == 0) {
        result = coreMotion.motion->Wait(command.axis);
    }
    if (result != 0) {
        return result;
    }

    command.axis = 4;
    command.target = 77.0;
    result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(command.axis);
}
