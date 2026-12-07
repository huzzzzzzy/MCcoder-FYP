#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask53(CoreMotion& coreMotion) {
    constexpr unsigned int axisCount = 2U;
    constexpr unsigned int pointCount = 5U;
    constexpr double pointData[axisCount][pointCount][3] = {
        {
            {0.0, 0.0, 0.0},
            {10.0, 100.0, 100.0},
            {20.0, 200.0, 200.0},
            {30.0, 100.0, 300.0},
            {60.0, 0.0, 400.0},
        },
        {
            {0.0, 0.0, 0.0},
            {20.0, 200.0, 100.0},
            {60.0, 400.0, 200.0},
            {100.0, 200.0, 300.0},
            {80.0, 0.0, 400.0},
        },
    };

    Motion::PVTIntplCommand command{};
    command.axisCount = axisCount;
    command.axis[0] = 3;
    command.axis[1] = 6;

    for (unsigned int axisIndex = 0; axisIndex < axisCount; ++axisIndex) {
        command.pointCount[axisIndex] = pointCount;
        for (unsigned int pointIndex = 0; pointIndex < pointCount;
             ++pointIndex) {
            command.points[axisIndex][pointIndex].pos =
                pointData[axisIndex][pointIndex][0];
            command.points[axisIndex][pointIndex].velocity =
                pointData[axisIndex][pointIndex][1];
            command.points[axisIndex][pointIndex].timeMilliseconds =
                pointData[axisIndex][pointIndex][2];
        }
    }

    int result = coreMotion.motion->StartPVT(&command);
    if (result != 0) {
        return result;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 3;
    axes.axis[1] = 6;
    return coreMotion.motion->Wait(&axes);
}
