#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a composite acceleration of 10000 axis
// units per second squared and a sample distance of 100 path units, and stop
// when the path buffer is empty.

// That sample also uses 100 sample-distance units. The caller must initialize
// both modules and prepare Axes 0 and 1. The look-ahead buffer is released on
// every post-creation path. Returns 0 on success, otherwise a native WMX3
// error code.

int RunCanonicalTask30(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int channel = 10;
    constexpr unsigned int pointCount = 4;
    constexpr double targets[pointCount][2] = {
        {50.0, 0.0},
        {50.0, 50.0},
        {0.0, 50.0},
        {0.0, 0.0},
    };
    constexpr double smoothRadii[pointCount] = {2.5, 5.0, 10.0, 0.0};

    int result = advancedMotion.advMotion->CreatePathIntplLookaheadBuffer(
        channel, 1000);
    if (result != 0) {
        return result;
    }

    AdvMotion::PathIntplLookaheadConfiguration configuration{};
    configuration.axisCount = 2;
    configuration.axis[0] = 0;
    configuration.axis[1] = 1;
    configuration.compositeVel = 1500.0;
    configuration.compositeAcc = 10000.0;
    configuration.sampleDistance = 100.0;
    configuration.stopOnEmptyBuffer = true;

    result = advancedMotion.advMotion->SetPathIntplLookaheadConfiguration(
        channel, &configuration);

    AdvMotion::PathIntplLookaheadCommand path{};
    path.numPoints = pointCount;
    for (unsigned int point = 0; point < pointCount; ++point) {
        path.point[point].type =
            AdvMotion::PathIntplLookaheadSegmentType::Linear;
        path.point[point].data.linear.axisCount = 2;
        path.point[point].data.linear.axis[0] = 0;
        path.point[point].data.linear.axis[1] = 1;
        path.point[point].data.linear.target[0] = targets[point][0];
        path.point[point].data.linear.target[1] = targets[point][1];
        path.point[point].data.linear.smoothRadius = smoothRadii[point];
    }

    if (result == 0) {
        result = advancedMotion.advMotion->AddPathIntplLookaheadCommand(
            channel, &path);
    }
    if (result == 0) {
        result =
            advancedMotion.advMotion->StartPathIntplLookahead(channel);
    }
    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 0;
        axes.axis[1] = 1;
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeResult =
        advancedMotion.advMotion->FreePathIntplLookaheadBuffer(channel);
    return result != 0 ? result : freeResult;
}
