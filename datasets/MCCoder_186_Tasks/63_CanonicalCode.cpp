#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask63(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr unsigned int pointCount = 6;
    constexpr double targets[2][pointCount] = {
        {-40.0, 10.0, -40.0, 10.0, -40.0, 10.0},
        {-30.0, -50.0, -70.0, -90.0, -110.0, -130.0},
    };
    constexpr double smoothRadii[pointCount] = {
        10.0, 20.0, 30.0, 40.0, 50.0, 0.0,
    };

    AdvMotion::PathIntplCommand path{};
    path.axis[0] = 3;
    path.axis[1] = 6;
    path.enableConstProfile = 1;
    path.enableAutoSmooth = 1;
    path.numPoints = pointCount;
    path.profile[0].type = ProfileType::Trapezoidal;
    path.profile[0].velocity = 1000.0;
    path.profile[0].acc = 10000.0;
    path.profile[0].dec = 10000.0;

    for (unsigned int point = 0; point < pointCount; ++point) {
        path.type[point] = AdvMotion::PathIntplSegmentType::Linear;
        path.target[0][point] = targets[0][point];
        path.target[1][point] = targets[1][point];
        path.autoSmoothRadius[point] = smoothRadii[point];
    }

    const int startResult =
        advancedMotion.advMotion->StartPathIntplPos(&path);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 3;
    axes.axis[1] = 6;
    return coreMotion.motion->Wait(&axes);
}
