#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The instruction specifies only the accelerating-side Jerk-Limited values.
// Mirror them on the decelerating side to form a complete symmetric profile.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask22(CoreMotion& coreMotion) {
    Motion::LinearIntplCommand command{};
    command.axisCount = 2;
    command.axis[0] = 2;
    command.axis[1] = 4;
    command.target[0] = -100.0;
    command.target[1] = -50.0;
    command.profile.type = ProfileType::JerkLimited;
    command.profile.velocity = 800.0;
    command.profile.acc = 8000.0;
    command.profile.dec = 8000.0;
    command.profile.jerkAcc = 20000.0;
    command.profile.jerkDec = 20000.0;

    const int startResult = coreMotion.motion->StartLinearIntplPos(&command);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 2;
    axes.axis[1] = 4;
    return coreMotion.motion->Wait(&axes);
}
