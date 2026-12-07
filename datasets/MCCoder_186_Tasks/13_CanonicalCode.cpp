#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask13(CoreMotion& coreMotion) {
    constexpr int axis = 13;
    constexpr int cycleCount = 4;
    constexpr double defaultAcceleration = 10000.0;

    Motion::JogCommand jogCommand{};
    jogCommand.axis = axis;
    jogCommand.profile.type = ProfileType::Trapezoidal;
    jogCommand.profile.acc = defaultAcceleration;
    jogCommand.profile.dec = defaultAcceleration;
    jogCommand.profile.startingVelocity = 0.0;
    jogCommand.profile.endVelocity = 0.0;

    for (int cycle = 0; cycle < cycleCount; ++cycle) {
        jogCommand.profile.velocity = 90.0;
        int result = coreMotion.motion->StartJog(&jogCommand);
        if (result != 0) {
            return result;
        }

        std::this_thread::sleep_for(std::chrono::milliseconds(1000));

        result = coreMotion.motion->Stop(axis);
        if (result != 0) {
            return result;
        }

        result = coreMotion.motion->Wait(axis);
        if (result != 0) {
            return result;
        }

        jogCommand.profile.velocity = -90.0;
        result = coreMotion.motion->StartJog(&jogCommand);
        if (result != 0) {
            return result;
        }

        std::this_thread::sleep_for(std::chrono::milliseconds(1000));

        result = coreMotion.motion->Stop(axis);
        if (result != 0) {
            return result;
        }

        result = coreMotion.motion->Wait(axis);
        if (result != 0) {
            return result;
        }
    }

    return 0;
}
