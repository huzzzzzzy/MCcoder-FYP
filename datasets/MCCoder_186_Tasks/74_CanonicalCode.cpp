#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a composite acceleration of 4000 axis
// units per second squared and a sample distance of 100 path units, and stop
// when the path buffer is empty. Treat both circular segments as
// through-and-end 3D arcs.

// WMX3 exposes a native through-and-end form for 3D look-ahead arcs. The
// second arc uses (30, 80, 10) as its defining through point. The look-ahead
// buffer is always released. Returns 0 on success, otherwise a native WMX3
// error code.

int RunCanonicalTask74(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int channel = 0;

    int result = advancedMotion.advMotion->CreatePathIntplLookaheadBuffer(
        channel, 1000);
    if (result != 0) {
        return result;
    }

    AdvMotion::PathIntplLookaheadConfiguration configuration{};
    configuration.axisCount = 4;
    configuration.axis[0] = 4;
    configuration.axis[1] = 6;
    configuration.axis[2] = 8;
    configuration.axis[3] = 9;
    configuration.compositeVel = 1000.0;
    configuration.compositeAcc = 4000.0;
    configuration.sampleDistance = 100.0;
    configuration.stopOnEmptyBuffer = true;

    result = advancedMotion.advMotion->SetPathIntplLookaheadConfiguration(
        channel, &configuration);

    AdvMotion::PathIntplLookaheadCommand path{};
    path.numPoints = 2;
    constexpr double throughPositions[2][3] = {
        {80.0, 30.0, 10.0},
        {30.0, 80.0, 10.0},
    };
    constexpr double endPositions[2][3] = {
        {100.0, 100.0, 0.0},
        {0.0, 0.0, 0.0},
    };
    constexpr double auxiliaryTargets[2] = {50.0, -50.0};

    for (unsigned int pointIndex = 0; pointIndex < 2U; ++pointIndex) {
        auto& point = path.point[pointIndex];
        point.type =
            AdvMotion::PathIntplLookaheadSegmentType::ThroughAndEnd3DCircular;
        auto& circle = point.data.throughAndEnd3DCircular;
        circle.axis[0] = 4;
        circle.axis[1] = 6;
        circle.axis[2] = 8;
        for (unsigned int dimension = 0; dimension < 3U; ++dimension) {
            circle.throughPos[dimension] =
                throughPositions[pointIndex][dimension];
            circle.endPos[dimension] = endPositions[pointIndex][dimension];
        }
        circle.auxiliaryAxisCount = 1;
        circle.auxiliaryAxis[0] = 9;
        circle.auxiliaryTarget[0] = auxiliaryTargets[pointIndex];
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
        axes.axisCount = 4;
        axes.axis[0] = 4;
        axes.axis[1] = 6;
        axes.axis[2] = 8;
        axes.axis[3] = 9;
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeResult =
        advancedMotion.advMotion->FreePathIntplLookaheadBuffer(channel);
    return result != 0 ? result : freeResult;
}
