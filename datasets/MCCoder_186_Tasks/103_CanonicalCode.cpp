#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// Starts Axes 3 and 4 together, waits for both, and then moves Axis 6.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask103(CoreMotion& coreMotion) {
    constexpr int axis3 = 3;
    constexpr int axis4 = 4;
    constexpr int axis6 = 6;

    Motion::PosCommand simultaneousCommands[2]{};
    simultaneousCommands[0].axis = axis3;
    simultaneousCommands[0].target = 36.0;
    simultaneousCommands[0].profile.type = ProfileType::Trapezoidal;
    simultaneousCommands[0].profile.velocity = 900.0;
    simultaneousCommands[0].profile.acc = 10000.0;
    simultaneousCommands[0].profile.dec = 10000.0;
    simultaneousCommands[0].profile.startingVelocity = 0.0;
    simultaneousCommands[0].profile.endVelocity = 0.0;

    simultaneousCommands[1] = simultaneousCommands[0];
    simultaneousCommands[1].axis = axis4;
    simultaneousCommands[1].target = 45.0;

    int result = coreMotion.motion->StartPos(2U, simultaneousCommands);
    if (result != 0) {
        return result;
    }

    AxisSelection simultaneousAxes{};
    simultaneousAxes.axisCount = 2;
    simultaneousAxes.axis[0] = axis3;
    simultaneousAxes.axis[1] = axis4;
    result = coreMotion.motion->Wait(&simultaneousAxes);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand command = simultaneousCommands[0];
    command.axis = axis6;
    command.target = 108.0;
    result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis6);
}
