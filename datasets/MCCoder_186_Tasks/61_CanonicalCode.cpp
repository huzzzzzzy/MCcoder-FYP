#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize both modules and prepare Axes 1 and 4 first.
// The spline buffer is released on every post-creation path.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask61(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int channel = 0;
    constexpr unsigned int pointCount = 7;
    constexpr double positions[pointCount][2] = {
        {0.0, 0.0},
        {25.0, -60.0},
        {50.0, 0.0},
        {75.0, -80.0},
        {100.0, 0.0},
        {125.0, 80.0},
        {150.0, 0.0},
    };

    int result = advancedMotion.advMotion->CreateSplineBuffer(channel, 200);
    if (result != 0) {
        return result;
    }

    AdvMotion::VelAccLimitedSplineCommand command{};
    command.dimensionCount = 2;
    command.axis[0] = 1;
    command.axis[1] = 4;
    command.velLimit[0] = 500.0;
    command.velLimit[1] = 800.0;
    command.accLimit[0] = 5000.0;
    command.accLimit[1] = 8000.0;
    command.compositeVel = 1000.0;
    command.compositeAcc = 10000.0;
    command.sampleMultiplier = 20;

    AdvMotion::SplinePoint points[pointCount]{};
    for (unsigned int point = 0; point < pointCount; ++point) {
        points[point].pos[0] = positions[point][0];
        points[point].pos[1] = positions[point][1];
    }

    result = advancedMotion.advMotion->StartCSplinePos(
        channel, &command, pointCount, points);
    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 1;
        axes.axis[1] = 4;
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeResult =
        advancedMotion.advMotion->FreeSplineBuffer(channel);
    return result != 0 ? result : freeResult;
}
