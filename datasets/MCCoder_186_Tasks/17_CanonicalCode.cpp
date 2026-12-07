#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Start the motion from rest and finish at zero velocity.

// The caller must initialize WMX3 communication and prepare Axes 7 and 5
// first. Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask17(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr unsigned int pointCount = 5;
    constexpr double defaultAcceleration = 10000.0;

    AdvMotion::PathIntplCommand path{};
    path.axis[0] = 7;
    path.axis[1] = 5;
    path.enableConstProfile = 1;
    path.numPoints = pointCount;

    path.profile[0].type = ProfileType::Trapezoidal;
    path.profile[0].velocity = 1000.0;
    path.profile[0].acc = defaultAcceleration;
    path.profile[0].dec = defaultAcceleration;

    for (unsigned int j = 0; j < pointCount; ++j) {
        path.type[j] = AdvMotion::PathIntplSegmentType::Linear;
        path.target[0][j] = 10.0 * j;
        path.target[1][j] = -10.0 * j;
    }

    const int startResult =
        advancedMotion.advMotion->StartPathIntplMov(&path);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 7;
    axes.axis[1] = 5;
    return coreMotion.motion->Wait(&axes);
}
