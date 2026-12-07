#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Use a starting velocity of 0 axis units per second.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask62(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr unsigned int pointCount = 8;
    constexpr double targets[2][pointCount] = {
        {50.0, 75.0, 75.0, 50.0, 0.0, -25.0, -25.0, 0.0},
        {0.0, 25.0, 50.0, 75.0, 75.0, 50.0, 25.0, 0.0},
    };
    constexpr double centers[2][pointCount] = {
        {0.0, 50.0, 0.0, 50.0, 0.0, 0.0, 0.0, 0.0},
        {0.0, 25.0, 0.0, 50.0, 0.0, 50.0, 0.0, 25.0},
    };
    constexpr double velocities[pointCount] = {
        1000.0, 900.0, 800.0, 700.0,
        600.0, 700.0, 800.0, 900.0,
    };

    AdvMotion::PathIntplCommand path{};
    path.axis[0] = 2;
    path.axis[1] = 5;
    path.enableConstProfile = 0;
    path.numPoints = pointCount;

    for (unsigned int point = 0; point < pointCount; ++point) {
        const bool circular = point % 2 == 1;
        path.type[point] = circular
            ? AdvMotion::PathIntplSegmentType::Circular
            : AdvMotion::PathIntplSegmentType::Linear;
        path.target[0][point] = targets[0][point];
        path.target[1][point] = targets[1][point];
        path.profile[point].type = ProfileType::Trapezoidal;
        path.profile[point].velocity = velocities[point];
        path.profile[point].acc = 10000.0;
        path.profile[point].dec = 10000.0;
        if (point + 1 < pointCount) {
            path.profile[point].endVelocity = velocities[point];
        }
        if (circular) {
            path.centerPos[0][point] = centers[0][point];
            path.centerPos[1][point] = centers[1][point];
            path.direction[point] = -1;
        }
    }

    const int startResult =
        advancedMotion.advMotion->StartPathIntplPos(&path);
    if (startResult != 0) {
        return startResult;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 2;
    axes.axis[1] = 5;
    return coreMotion.motion->Wait(&axes);
}
