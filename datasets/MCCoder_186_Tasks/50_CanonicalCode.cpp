#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask50(CoreMotion& coreMotion) {
    Motion::LinearIntplCommand command{};
    command.axisCount = 2;
    command.axis[0] = 0;
    command.axis[1] = 3;
    command.target[0] = 80.0;
    command.target[1] = 0.0;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1500.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartLinearIntplPos(&command);
    if (result != 0) {
        return result;
    }

    // Let the first interpolation enter motion before registering its trigger,
    // matching the native WMX3 triggered-interpolation example.
    std::this_thread::sleep_for(std::chrono::milliseconds(1));

    Trigger trigger{};
    trigger.triggerAxis = 0;
    trigger.triggerType = TriggerType::RemainingDistance;
    trigger.triggerValue = 10.0;

    Motion::WaitCondition overrideReady{};
    overrideReady.waitConditionType =
        Motion::WaitConditionType::MotionStartedOverrideReady;
    overrideReady.axisCount = 1;
    overrideReady.axis[0] = 0;

    constexpr double targets[][2] = {
        {80.0, 80.0},
        {0.0, 80.0},
        {0.0, 0.0},
    };
    constexpr int previousCommandStarting = 1563;
    for (unsigned int index = 0; index < 3; ++index) {
        command.target[0] = targets[index][0];
        command.target[1] = targets[index][1];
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

        if (index + 1 < 3) {
            result = coreMotion.motion->Wait(&overrideReady);
            if (result != 0) {
                return result;
            }
        }
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 0;
    axes.axis[1] = 3;
    return coreMotion.motion->Wait(&axes);
}
