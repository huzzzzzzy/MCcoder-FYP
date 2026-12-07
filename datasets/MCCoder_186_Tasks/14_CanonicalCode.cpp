#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize WMX3 communication and prepare Axis 4 first.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask14(CoreMotion& coreMotion) {
    constexpr int axis = 4;

    Motion::JogCommand jogCommand{};
    jogCommand.axis = axis;
    jogCommand.profile.type = ProfileType::TimeAccTrapezoidal;
    jogCommand.profile.velocity = 90.0;
    jogCommand.profile.accTimeMilliseconds = 20.0;
    jogCommand.profile.decTimeMilliseconds = 20.0;
    jogCommand.profile.startingVelocity = 0.0;
    jogCommand.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartJog(&jogCommand);
    if (result != 0) {
        return result;
    }

    std::this_thread::sleep_for(std::chrono::milliseconds(120));

    result = coreMotion.motion->Stop(axis);
    if (result != 0) {
        return result;
    }

    return coreMotion.motion->Wait(axis);
}
