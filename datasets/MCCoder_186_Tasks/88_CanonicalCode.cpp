#include "CompensationApi.h"
#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// Backlash compensation is disabled on every exit path after it has been
// enabled. Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask88(Compensation& compensation,
                       CoreMotion& coreMotion) {
    constexpr int axis = 8;
    constexpr double defaultAcceleration = 10000.0;

    BacklashCompensationData backlash{};
    backlash.enable = 1;
    backlash.offsetDirection = 1;
    backlash.backlashHigh = 11.0;
    backlash.backlashLow = 4.0;
    backlash.distanceHigh = 80.0;
    backlash.distanceLow = 30.0;

    compensation.DisableBacklashCompensation(axis);
    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    int result = compensation.SetBacklashCompensation(axis, &backlash);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand move{};
    move.axis = axis;
    move.target = 122.6;
    move.profile.type = ProfileType::Trapezoidal;
    move.profile.velocity = 2000.0;
    move.profile.acc = defaultAcceleration;
    move.profile.dec = defaultAcceleration;
    move.profile.startingVelocity = 0.0;
    move.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&move);
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }

    const int disableResult = compensation.DisableBacklashCompensation(axis);
    return result != 0 ? result : disableResult;
}
