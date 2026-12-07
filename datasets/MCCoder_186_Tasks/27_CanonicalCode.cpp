#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// The caller must initialize both modules and prepare Axes 7 and 8 first.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask27(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr unsigned int pointCount = 10;
    constexpr double targets[pointCount][2] = {
        {0.00, 0.00},
        {22.45, -69.10},
        {95.11, -69.10},
        {36.33, -111.80},
        {58.78, -180.90},
        {0.00, -138.20},
        {-58.78, -180.90},
        {-36.33, -111.80},
        {-95.11, -69.10},
        {-22.45, -69.10},
    };

    AdvMotion::PathIntplCommand path{};
    path.axis[0] = 7;
    path.axis[1] = 8;
    path.enableConstProfile = 1;
    path.numPoints = pointCount;
    path.profile[0].type = ProfileType::Trapezoidal;
    path.profile[0].velocity = 1500.0;
    path.profile[0].acc = 10000.0;
    path.profile[0].dec = 10000.0;

    for (unsigned int point = 0; point < pointCount; ++point) {
        path.type[point] = AdvMotion::PathIntplSegmentType::Linear;
        path.target[0][point] = targets[point][0];
        path.target[1][point] = targets[point][1];
    }

    const int startResult =
        advancedMotion.advMotion->StartPathIntplPos(&path);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 7;
    axes.axis[1] = 8;
    return coreMotion.motion->Wait(&axes);
}
