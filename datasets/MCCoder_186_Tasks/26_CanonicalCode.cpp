#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Start the motion from rest and finish at zero velocity. After both
// master-axis moves finish, disengage the synchronous relationship for Axis
// 7.

// The caller must initialize CoreMotion and prepare Axes 6 and 7 first.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask26(CoreMotion& coreMotion) {
    constexpr double targets[] = {120.0, 240.0};

    int result = coreMotion.sync->SetSyncMasterSlave(6, 7);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand command{};
    command.axis = 6;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;

    for (const double target : targets) {
        command.target = target;

        result = coreMotion.motion->StartPos(&command);
        if (result != 0) {
            break;
        }

        result = coreMotion.motion->Wait(6);
        if (result != 0) {
            break;
        }
    }

    const int resolveResult = coreMotion.sync->ResolveSync(7);
    if (resolveResult == 0) {
        // ResolveSync is applied on the following controller cycle. Give the
        // slave state time to clear before the outer program performs cleanup.
        std::this_thread::sleep_for(std::chrono::milliseconds(20));
    }
    return result != 0 ? result : resolveResult;
}
