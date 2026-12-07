#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize WMX3 communication and prepare Axis 1 first.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask1(CoreMotion& coreMotion) {
    constexpr int axis = 1;

    Motion::PosCommand posCommand{};
    posCommand.axis = axis;
    posCommand.target = 130.2;
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.profile.velocity = 1060.0;
    posCommand.profile.acc = 11000.0;
    posCommand.profile.dec = 11000.0;

    const int startResult = coreMotion.motion->StartPos(&posCommand);
    if (startResult != 0) {
        return startResult;
    }

    return coreMotion.motion->Wait(axis);
}
