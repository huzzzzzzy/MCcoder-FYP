#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// The caller must initialize both modules and prepare Axes 5 and 6 first.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask15(CoreMotion& coreMotion, AdvancedMotion& advancedMotion) {
    constexpr double defaultAcceleration = 10000.0;

    AdvMotion::PathIntplCommand path{};
    path.axis[0] = 5;
    path.axis[1] = 6;
    path.enableConstProfile = 1;
    path.numPoints = 4;
    path.profile[0].type = ProfileType::Trapezoidal;
    path.profile[0].velocity = 1200.0;
    path.profile[0].acc = defaultAcceleration;
    path.profile[0].dec = defaultAcceleration;
    path.profile[0].startingVelocity = 0.0;
    path.profile[0].endVelocity = 0.0;

    path.type[0] = AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][0] = -50.0;
    path.target[1][0] = -50.0;

    path.type[1] = AdvMotion::PathIntplSegmentType::Circular;
    path.target[0][1] = -100.0;
    path.target[1][1] = -100.0;
    path.centerPos[0][1] = 0.0;
    path.centerPos[1][1] = 0.0;
    path.direction[1] = -1;  // Native C++: -1 is clockwise.

    path.type[2] = AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][2] = 50.0;
    path.target[1][2] = 50.0;

    path.type[3] = AdvMotion::PathIntplSegmentType::Circular;
    path.target[0][3] = -100.0;
    path.target[1][3] = -100.0;
    path.centerPos[0][3] = 0.0;
    path.centerPos[1][3] = 0.0;
    path.direction[3] = 1;  // Native C++: +1 is counterclockwise.

    const int startResult =
        advancedMotion.advMotion->StartPathIntplPos(&path);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 5;
    axes.axis[1] = 6;
    return coreMotion.motion->Wait(&axes);
}
