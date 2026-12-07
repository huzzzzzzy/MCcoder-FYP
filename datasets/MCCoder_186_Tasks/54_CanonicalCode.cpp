#include "CoreMotionApi.h"

#include <cmath>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask54(CoreMotion& coreMotion) {
    constexpr unsigned int pointCount = 20U;
    constexpr double pi = 3.14159265358979323846;
    constexpr double radius = 50.0;
    constexpr double centerX = -50.0;
    constexpr double centerY = 0.0;
    constexpr double pointVelocity = 100.0;
    constexpr double timeIncrementMilliseconds = 100.0;

    Motion::PVTIntplCommand command{};
    command.axisCount = 2U;
    command.axis[0] = 4;
    command.axis[1] = 5;
    command.pointCount[0] = pointCount;
    command.pointCount[1] = pointCount;

    // Sample 20 equally spaced, unique points around the circle. The first
    // point is at time zero; each following point is 100 ms later.
    for (unsigned int index = 0; index < pointCount; ++index) {
        const double i = static_cast<double>(index);
        const double angle = 2.0 * pi * i / static_cast<double>(pointCount);
        const double time = i * timeIncrementMilliseconds;

        command.points[0][index].pos = centerX + radius * std::cos(angle);
        command.points[0][index].velocity = pointVelocity;
        command.points[0][index].timeMilliseconds = time;

        command.points[1][index].pos = centerY + radius * std::sin(angle);
        command.points[1][index].velocity = pointVelocity;
        command.points[1][index].timeMilliseconds = time;
    }

    int result = coreMotion.motion->StartPVT(&command);
    if (result != 0) {
        return result;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 4;
    axes.axis[1] = 5;
    return coreMotion.motion->Wait(&axes);
}
