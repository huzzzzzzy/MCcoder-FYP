#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize WMX3 communication and prepare Axis 11 first.
// A trapezoidal jog profile expresses the requested acceleration, while the
// Stop overload explicitly applies the requested 3000-unit deceleration.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask11(CoreMotion& coreMotion) {
    constexpr int axis = 11;
    constexpr double stopDeceleration = 3000.0;

    Motion::JogCommand jogCommand{};
    jogCommand.axis = axis;
    jogCommand.profile.type = ProfileType::Trapezoidal;
    jogCommand.profile.velocity = 100.0;
    jogCommand.profile.acc = 1000.0;
    jogCommand.profile.dec = stopDeceleration;
    jogCommand.profile.startingVelocity = 0.0;
    jogCommand.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartJog(&jogCommand);
    if (result != 0) {
        return result;
    }

    std::this_thread::sleep_for(std::chrono::milliseconds(1100));

    result = coreMotion.motion->Stop(axis, stopDeceleration);
    if (result != 0) {
        return result;
    }

    return coreMotion.motion->Wait(axis);
}
