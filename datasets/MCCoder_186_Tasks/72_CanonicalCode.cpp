#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a composite acceleration of 10000 axis
// units per second squared and a sample distance of 100 path units, and stop
// when the path buffer is empty. Interpret the circular segment as one
// complete counterclockwise revolution of 360 degrees around (50, 50),
// starting and ending at (50, 0) and passing through (50, 100).

// The buffer is always released. Returns 0 on success, otherwise a native
// WMX3 error code.

int RunCanonicalTask72(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int channel = 0;

    int result = advancedMotion.advMotion->CreatePathIntplLookaheadBuffer(
        channel, 1000);
    if (result != 0) {
        return result;
    }

    AdvMotion::PathIntplLookaheadConfiguration configuration{};
    configuration.axisCount = 2;
    configuration.axis[0] = 2;
    configuration.axis[1] = 7;
    configuration.compositeVel = 2200.0;
    configuration.compositeAcc = 10000.0;
    configuration.sampleDistance = 100.0;
    configuration.stopOnEmptyBuffer = true;

    result = advancedMotion.advMotion->SetPathIntplLookaheadConfiguration(
        channel, &configuration);

    AdvMotion::PathIntplLookaheadCommand path{};
    path.numPoints = 6;

    auto& firstLine = path.point[0];
    firstLine.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    firstLine.data.linear.axisCount = 2;
    firstLine.data.linear.axis[0] = 2;
    firstLine.data.linear.axis[1] = 7;
    firstLine.data.linear.target[0] = 50.0;
    firstLine.data.linear.target[1] = 0.0;

    // Start and end are both (50, 0), so ThroughAndEndCircular is invalid.
    // Represent the requested full circle with its center and 360-degree arc;
    // this passes through (50, 100) halfway around the path.
    auto& circle = path.point[1];
    circle.type =
        AdvMotion::PathIntplLookaheadSegmentType::CenterAndLengthCircular;
    circle.data.centerAndLengthCircular.axis[0] = 2;
    circle.data.centerAndLengthCircular.axis[1] = 7;
    circle.data.centerAndLengthCircular.centerPos[0] = 50.0;
    circle.data.centerAndLengthCircular.centerPos[1] = 50.0;
    circle.data.centerAndLengthCircular.arcLengthDegree = 360.0;
    circle.data.centerAndLengthCircular.clockwise = 0;

    auto& secondLine = path.point[2];
    secondLine.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    secondLine.data.linear.axisCount = 2;
    secondLine.data.linear.axis[0] = 2;
    secondLine.data.linear.axis[1] = 7;
    secondLine.data.linear.target[0] = 100.0;
    secondLine.data.linear.target[1] = 0.0;

    path.point[3].type = AdvMotion::PathIntplLookaheadSegmentType::Sleep;
    path.point[3].data.sleep.milliseconds = 500;

    constexpr double remainingTargets[2][2] = {
        {150.0, 100.0},
        {200.0, 0.0},
    };
    for (unsigned int index = 0; index < 2U; ++index) {
        auto& line = path.point[index + 4U];
        line.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
        line.data.linear.axisCount = 2;
        line.data.linear.axis[0] = 2;
        line.data.linear.axis[1] = 7;
        line.data.linear.target[0] = remainingTargets[index][0];
        line.data.linear.target[1] = remainingTargets[index][1];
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
        axes.axis[0] = 2;
        axes.axis[1] = 7;
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeResult =
        advancedMotion.advMotion->FreePathIntplLookaheadBuffer(channel);
    return result != 0 ? result : freeResult;
}
