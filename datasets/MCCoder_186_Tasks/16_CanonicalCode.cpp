#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: The acceleration and deceleration are both
// 10000 axis units per second squared. Start the motion from rest and finish
// at zero velocity.

// The caller must initialize WMX3 communication and prepare Axes 6 and 4
// first. Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask16(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr double defaultAcceleration = 10000.0;

    AdvMotion::PathIntplCommand path{};
    path.axis[0] = 6;
    path.axis[1] = 4;
    path.enableConstProfile = 1;
    path.numPoints = 2;

    path.profile[0].type = ProfileType::Parabolic;
    path.profile[0].velocity = 1200.0;
    path.profile[0].acc = defaultAcceleration;
    path.profile[0].dec = defaultAcceleration;

    path.type[0] = AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][0] = 100.0;
    path.target[1][0] = 100.0;

    path.type[1] = AdvMotion::PathIntplSegmentType::Circular;
    path.target[0][1] = 0.0;
    path.target[1][1] = 0.0;
    path.centerPos[0][1] = 50.0;
    path.centerPos[1][1] = 50.0;
    path.direction[1] = -1;  // Native WMX3 C++: -1 is clockwise.

    const int startResult =
        advancedMotion.advMotion->StartPathIntplPos(&path);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 6;
    axes.axis[1] = 4;
    return coreMotion.motion->Wait(&axes);
}
