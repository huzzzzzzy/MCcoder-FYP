#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask21(CoreMotion& coreMotion) {
    Motion::LinearIntplCommand command{};
    command.axisCount = 2;
    command.axis[0] = 1;
    command.axis[1] = 2;
    command.target[0] = 100.0;
    command.target[1] = 150.0;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;

    const int startResult = coreMotion.motion->StartLinearIntplPos(&command);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 1;
    axes.axis[1] = 2;
    return coreMotion.motion->Wait(&axes);
}
