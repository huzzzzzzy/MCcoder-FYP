#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask51(CoreMotion& coreMotion) {
    constexpr unsigned int pointCount = 6U;
    constexpr double pointData[pointCount][3] = {
        {0.0, 0.0, 0.0},
        {50.0, 1000.0, 100.0},
        {100.0, 2000.0, 200.0},
        {200.0, 3000.0, 300.0},
        {300.0, 1000.0, 400.0},
        {200.0, 0.0, 500.0},
    };

    Motion::PVTCommand command{};
    command.axis = 1;
    command.pointCount = pointCount;

    for (unsigned int index = 0; index < pointCount; ++index) {
        command.points[index].pos = pointData[index][0];
        command.points[index].velocity = pointData[index][1];
        command.points[index].timeMilliseconds = pointData[index][2];
    }

    int result = coreMotion.motion->StartPVT(&command);
    if (result != 0) {
        return result;
    }

    return coreMotion.motion->Wait(command.axis);
}
