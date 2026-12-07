#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Use a velocity of 1000 axis units per second. Start the motion
// from rest and finish at zero velocity.

// The second move is issued only when the requested Pos Cmd status equals
// 200. Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask159(CoreMotion& coreMotion) {
    constexpr int axis = 5;

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = 200.0;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    result = coreMotion.motion->Wait(axis);
    if (result != 0) {
        return result;
    }

    CoreMotionStatus status{};
    result = coreMotion.GetStatus(&status);
    if (result != 0) {
        return result;
    }

    if (status.axesStatus[axis].posCmd == 200.0) {
        command.target = 50.0;
        result = coreMotion.motion->StartPos(&command);
        if (result != 0) {
            return result;
        }
        result = coreMotion.motion->Wait(axis);
    }
    return result;
}
