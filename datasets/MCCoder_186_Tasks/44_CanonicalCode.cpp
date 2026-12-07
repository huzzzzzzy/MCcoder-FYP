#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Start the
// motion from rest and finish at zero velocity. Use a velocity of 1000 axis
// units per second for the triggered Axis 8 move.

// Returns a native WMX3 error code on failure.

int RunCanonicalTask44(CoreMotion& coreMotion) {
    Motion::LinearIntplCommand interpolation{};
    interpolation.axisCount = 2;
    interpolation.axis[0] = 4;
    interpolation.axis[1] = 5;
    interpolation.target[0] = 100.0;
    interpolation.target[1] = 50.0;
    interpolation.profile.type = ProfileType::Trapezoidal;
    interpolation.profile.velocity = 1000.0;
    interpolation.profile.acc = 10000.0;
    interpolation.profile.dec = 10000.0;

    int result = coreMotion.motion->StartLinearIntplPos(&interpolation);
    if (result != 0) {
        return result;
    }

    std::this_thread::sleep_for(std::chrono::milliseconds(1));

    Motion::PosCommand triggeredMove{};

    Trigger triggeredMoveTrigger{};
    triggeredMove.axis = 8;
    triggeredMove.target = 200.0;
    triggeredMove.profile.type = ProfileType::Trapezoidal;
    triggeredMove.profile.velocity = 1000.0;
    triggeredMove.profile.acc = 10000.0;
    triggeredMove.profile.dec = 10000.0;
    triggeredMoveTrigger.triggerAxis = 4;
    triggeredMoveTrigger.triggerType = TriggerType::DistanceToTarget;
    triggeredMoveTrigger.triggerValue = 20.0;
    triggeredMove.SetTrigger(triggeredMoveTrigger);

    constexpr int previousCommandStarting = 1563;
    for (unsigned int retry = 0; retry < 10U; ++retry) {
        result = coreMotion.motion->StartPos(&triggeredMove);
        if (result != previousCommandStarting) {
            break;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(1));
    }
    if (result != 0) {
        return result;
    }

    AxisSelection axes{};
    axes.axisCount = 3;
    axes.axis[0] = 4;
    axes.axis[1] = 5;
    axes.axis[2] = 8;
    return coreMotion.motion->Wait(&axes);
}
