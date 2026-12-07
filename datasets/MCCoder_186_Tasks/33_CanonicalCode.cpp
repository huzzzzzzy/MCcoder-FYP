#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask33(CoreMotion& coreMotion) {
    Motion::HelicalIntplCommand command{};
    command.axis[0] = 3;
    command.axis[1] = 6;
    command.zAxis = 4;
    command.centerPos[0] = 50.0;
    command.centerPos[1] = 50.0;
    command.zEndPos = 200.0;
    command.clockwise = 0;
    command.arcLengthDegree = 1080.0;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 2048.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;

    const int startResult = coreMotion.motion->StartHelicalIntplPos(&command);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 3;
    axes.axis[0] = 3;
    axes.axis[1] = 6;
    axes.axis[2] = 4;
    return coreMotion.motion->Wait(&axes);
}
