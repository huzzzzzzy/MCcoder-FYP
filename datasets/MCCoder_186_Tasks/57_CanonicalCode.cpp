#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize Core Motion and prepare Axis 7 first.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask57(CoreMotion& coreMotion) {
    constexpr int axis = 7;
    constexpr unsigned int pointCount = 5;
    constexpr double pointData[pointCount][2] = {
        {700.0, 0.0},
        {-700.0, 100.0},
        {700.0, 200.0},
        {-700.0, 300.0},
        {0.0, 400.0},
    };

    Motion::ATCommand command{};
    command.axis = axis;
    command.pointCount = pointCount;
    for (unsigned int point = 0; point < pointCount; ++point) {
        command.points[point].acc = pointData[point][0];
        command.points[point].timeMilliseconds = pointData[point][1];
    }

    const int startResult = coreMotion.motion->StartAT(&command);
    if (startResult != 0) {
        return startResult;
    }

    return coreMotion.motion->Wait(axis);
}
