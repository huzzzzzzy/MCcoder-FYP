#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Match the deceleration to the specified
// acceleration; both are 5000 axis units per second squared. Start the motion
// from rest and finish at zero velocity.

// The caller must initialize both modules and prepare Axes 9 and 6 first. The
// spline buffer is released on every post-creation path. Returns 0 on
// success, otherwise a native WMX3 error code.

int RunCanonicalTask60(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int splineChannel = 0;
    constexpr unsigned int pointCount = 5;
    constexpr double positions[pointCount][2] = {
        {0.0, 0.0},
        {30.0, 50.0},
        {60.0, 0.0},
        {90.0, 50.0},
        {120.0, 0.0},
    };

    int result =
        advancedMotion.advMotion->CreateSplineBuffer(splineChannel, 100);
    if (result != 0) {
        return result;
    }

    AdvMotion::ProfileSplineCommand command{};
    command.dimensionCount = 2;
    command.axis[0] = 9;
    command.axis[1] = 6;
    command.profile.type = ProfileType::SCurve;
    command.profile.velocity = 1200.0;
    command.profile.acc = 5000.0;
    command.profile.dec = 5000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    AdvMotion::SplinePoint points[pointCount]{};
    for (unsigned int point = 0; point < pointCount; ++point) {
        points[point].pos[0] = positions[point][0];
        points[point].pos[1] = positions[point][1];
    }

    result = advancedMotion.advMotion->StartCSplinePos(
        splineChannel, &command, pointCount, points);
    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 9;
        axes.axis[1] = 6;
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeResult =
        advancedMotion.advMotion->FreeSplineBuffer(splineChannel);
    return result != 0 ? result : freeResult;
}
