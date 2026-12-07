#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize both modules and prepare Axes 8 and 9 first.
// The spline buffer created here is released on every post-creation path.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask28(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int splineChannel = 0;
    constexpr unsigned int pointCount = 9;
    constexpr double positions[pointCount][2] = {
        {0.0, 0.0},
        {10.0, -10.0},
        {-20.0, 20.0},
        {30.0, -30.0},
        {-40.0, 40.0},
        {50.0, -50.0},
        {-60.0, 60.0},
        {70.0, -70.0},
        {0.0, 0.0},
    };

    int result =
        advancedMotion.advMotion->CreateSplineBuffer(splineChannel, 100);
    if (result != 0) {
        return result;
    }

    AdvMotion::TotalTimeSplineCommand command{};
    command.dimensionCount = 2;
    command.axis[0] = 8;
    command.axis[1] = 9;
    command.totalTimeMilliseconds = 1000.0;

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
        axes.axis[0] = 8;
        axes.axis[1] = 9;
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeResult =
        advancedMotion.advMotion->FreeSplineBuffer(splineChannel);
    return result != 0 ? result : freeResult;
}
