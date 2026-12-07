#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask25(CoreMotion& coreMotion) {
    Motion::LinearIntplCommand command{};
    command.axisCount = 2;
    command.axis[0] = 5;
    command.axis[1] = 6;
    command.target[0] = 200.0;
    command.target[1] = 20.0;
    command.profile.type = ProfileType::AdvancedS;
    command.profile.velocity = 1000.0;
    command.profile.acc = 8000.0;
    command.profile.dec = 8000.0;
    command.profile.jerkAccRatio = 0.8;
    command.profile.jerkDecRatio = 0.8;

    const int startResult = coreMotion.motion->StartLinearIntplMov(&command);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 5;
    axes.axis[1] = 6;
    return coreMotion.motion->Wait(&axes);
}
