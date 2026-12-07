#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// Both coordinated moves use native two-axis interpolation commands. Returns
// 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask115(CoreMotion& coreMotion) {
    Motion::PosCommand initialMove{};
    initialMove.axis = 5;
    initialMove.target = -55.0;
    initialMove.profile.type = ProfileType::SCurve;
    initialMove.profile.velocity = 1000.0;
    initialMove.profile.acc = 10000.0;
    initialMove.profile.dec = 10000.0;
    initialMove.profile.startingVelocity = 0.0;
    initialMove.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&initialMove);
    if (result == 0) {
        result = coreMotion.motion->Wait(initialMove.axis);
    }
    if (result != 0) {
        return result;
    }

    constexpr double a = 6.0;
    constexpr double b = a + 1.0;
    constexpr double c = a * 10.0;
    constexpr double d = c - b;

    Motion::LinearIntplCommand linear{};
    linear.axisCount = 2;
    linear.axis[0] = 5;
    linear.axis[1] = 2;
    linear.target[0] = a;
    linear.target[1] = c;
    linear.profile.type = ProfileType::Trapezoidal;
    linear.profile.velocity = 1000.0;
    linear.profile.acc = 10000.0;
    linear.profile.dec = 10000.0;
    linear.profile.startingVelocity = 0.0;
    linear.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartLinearIntplPos(&linear);
    if (result != 0) {
        return result;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 5;
    axes.axis[1] = 2;
    result = coreMotion.motion->Wait(&axes);
    if (result != 0) {
        return result;
    }

    std::this_thread::sleep_for(std::chrono::milliseconds(1100));

    Motion::CenterAndLengthCircularIntplCommand circle{};
    circle.axis[0] = 5;
    circle.axis[1] = 2;
    circle.centerPos[0] = 50.0;
    circle.centerPos[1] = 50.0;
    circle.clockwise = 0;
    circle.arcLengthDegree = d;
    circle.profile.type = ProfileType::Trapezoidal;
    circle.profile.velocity = c;
    circle.profile.acc = 10000.0;
    circle.profile.dec = 10000.0;
    circle.profile.startingVelocity = 0.0;
    circle.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartCircularIntplPos(&circle);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(&axes);
}
