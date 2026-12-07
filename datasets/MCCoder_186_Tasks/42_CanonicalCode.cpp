#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask42(CoreMotion& coreMotion) {
    Motion::LinearIntplCommand command{};
    command.axisCount = 2;
    command.axis[0] = 2;
    command.axis[1] = 5;
    command.target[0] = 111.0;
    command.target[1] = 222.0;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.maxVelocity[0] = 555.0;
    command.maxVelocity[1] = 666.0;
    command.maxAcc[0] = 8888.0;
    command.maxAcc[1] = 9999.0;
    command.maxDec[0] = 8888.0;
    command.maxDec[1] = 9999.0;

    const int startResult = coreMotion.motion->StartLinearIntplPos(&command);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 2;
    axes.axis[1] = 5;
    return coreMotion.motion->Wait(&axes);
}
