#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

#include <cmath>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a composite acceleration of 4000 axis
// units per second squared and stop when the path buffer is empty.

// The look-ahead buffer is always released. Returns 0 on success, otherwise a
// native WMX3 error code.

int RunCanonicalTask71(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int channel = 0;
    constexpr unsigned int pointCount = 18U;
    constexpr double pi = 3.14159265358979323846;
    constexpr double radius = 100.0;

    int result = advancedMotion.advMotion->CreatePathIntplLookaheadBuffer(
        channel, 1000);
    if (result != 0) {
        return result;
    }

    AdvMotion::PathIntplLookaheadConfiguration configuration{};
    configuration.axisCount = 2;
    configuration.axis[0] = 1;
    configuration.axis[1] = 5;
    configuration.compositeVel = 1600.0;
    configuration.compositeAcc = 4000.0;
    configuration.sampleDistance = 50.0;
    configuration.setAngleTolerance = true;
    configuration.angleToleranceDegrees = 11.0;
    configuration.stopOnEmptyBuffer = true;

    result = advancedMotion.advMotion->SetPathIntplLookaheadConfiguration(
        channel, &configuration);

    AdvMotion::PathIntplLookaheadCommand path{};
    path.numPoints = pointCount;
    for (unsigned int pointIndex = 0;
         pointIndex < pointCount;
         ++pointIndex) {
        const double angle =
            static_cast<double>(pointIndex + 1U) * 2.0 * pi /
            static_cast<double>(pointCount);
        auto& point = path.point[pointIndex];
        point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
        point.data.linear.axisCount = 2;
        point.data.linear.axis[0] = 1;
        point.data.linear.axis[1] = 5;
        // A circle of radius 100 starting at (0, 0) has center (-100, 0).
        point.data.linear.target[0] = -radius + radius * std::cos(angle);
        point.data.linear.target[1] = radius * std::sin(angle);
    }

    if (result == 0) {
        result = advancedMotion.advMotion->AddPathIntplLookaheadCommand(
            channel, &path);
    }
    if (result == 0) {
        result = advancedMotion.advMotion->StartPathIntplLookahead(channel);
    }
    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 1;
        axes.axis[1] = 5;
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeResult =
        advancedMotion.advMotion->FreePathIntplLookaheadBuffer(channel);
    return result != 0 ? result : freeResult;
}
