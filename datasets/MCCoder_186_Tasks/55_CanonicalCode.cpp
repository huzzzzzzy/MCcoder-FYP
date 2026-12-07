#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask55(CoreMotion& coreMotion) {
    constexpr unsigned int pointCount = 5U;
    constexpr double pointData[pointCount][2] = {
        {50.0, 0.0},
        {-50.0, 100.0},
        {50.0, 200.0},
        {-50.0, 300.0},
        {0.0, 400.0},
    };

    Motion::PTCommand command{};
    command.axis = 5;
    command.pointCount = pointCount;

    for (unsigned int index = 0; index < pointCount; ++index) {
        command.points[index].pos = pointData[index][0];
        command.points[index].timeMilliseconds = pointData[index][1];
    }

    int result = coreMotion.motion->StartPT(&command);
    if (result != 0) {
        return result;
    }

    return coreMotion.motion->Wait(command.axis);
}
