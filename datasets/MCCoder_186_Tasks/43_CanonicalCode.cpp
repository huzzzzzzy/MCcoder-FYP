#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask43(CoreMotion& coreMotion) {
    Motion::LinearIntplCommand command{};
    command.axisCount = 2;
    command.axis[0] = 3;
    command.axis[1] = 6;
    command.target[0] = 200.0;
    command.target[1] = 100.0;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;

    int result = coreMotion.motion->StartLinearIntplPos(&command);
    if (result != 0) {
        return result;
    }

    // Allow the initial interpolation to enter motion before registering the
    // trigger, matching the native WMX3 triggered-interpolation sample.
    std::this_thread::sleep_for(std::chrono::milliseconds(1));

    command.target[0] = -50.0;
    command.target[1] = -100.0;
    Trigger trigger{};
    trigger.triggerAxis = 3;
    trigger.triggerType = TriggerType::CompletedDistance;
    trigger.triggerValue = 100.0;

    constexpr int previousCommandStarting = 1563;
    for (unsigned int retry = 0; retry < 10U; ++retry) {
        command.SetTrigger(trigger);
        result = coreMotion.motion->StartLinearIntplPos(&command);
        if (result != previousCommandStarting) {
            break;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(1));
    }
    if (result != 0) {
        return result;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 3;
    axes.axis[1] = 6;
    return coreMotion.motion->Wait(&axes);
}
