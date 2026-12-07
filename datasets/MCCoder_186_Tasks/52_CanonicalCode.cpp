#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask52(CoreMotion& coreMotion) {
    constexpr unsigned int pointCount = 10U;

    Motion::PVTCommand command{};
    command.axis = 2;
    command.pointCount = pointCount;

    for (unsigned int index = 0; index < pointCount; ++index) {
        const double i = static_cast<double>(index);
        command.points[index].pos = -2.0 * i;
        command.points[index].velocity = 5.0 * i;
        command.points[index].timeMilliseconds = 10.0 * i;
    }

    int result = coreMotion.motion->StartPVT(&command);
    if (result != 0) {
        return result;
    }

    return coreMotion.motion->Wait(command.axis);
}
