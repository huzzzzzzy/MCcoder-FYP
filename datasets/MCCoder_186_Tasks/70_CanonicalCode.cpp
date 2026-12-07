#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a composite acceleration of 2000 axis
// units per second squared; the stated value of 8800 remains the separate
// per-axis acceleration limit. Stop when the path buffer is empty.

// The channel buffer is released on every post-creation exit path. Returns 0
// on success, a native WMX3 error code on API failure, or -1 on status
// timeout.

int RunCanonicalTask70(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int channel = 0;
    constexpr unsigned int pointCount = 5;
    constexpr double targets[pointCount][2] = {
        {200.0, 0.0},
        {200.0, 200.0},
        {0.0, 200.0},
        {0.0, 0.0},
        {200.0, 200.0},
    };

    int result = advancedMotion.advMotion->CreatePathIntplLookaheadBuffer(
        channel, 1000);
    if (result != 0) {
        return result;
    }

    AdvMotion::PathIntplLookaheadConfiguration configuration{};
    configuration.axisCount = 2;
    configuration.axis[0] = 1;
    configuration.axis[1] = 4;
    configuration.compositeVel = 1100.0;
    configuration.compositeAcc = 2000.0;
    configuration.sampleDistance = 50.0;
    configuration.stopOnEmptyBuffer = true;
    configuration.accLimit[0] = 8800.0;
    configuration.accLimit[1] = 8800.0;
    configuration.velocityLimit[0] = 700.0;
    configuration.velocityLimit[1] = 500.0;
    result = advancedMotion.advMotion->SetPathIntplLookaheadConfiguration(
        channel, &configuration);

    AdvMotion::PathIntplLookaheadCommand path{};
    if (result == 0) {
        path.numPoints = pointCount;
        for (unsigned int point = 0; point < pointCount; ++point) {
            auto& commandPoint = path.point[point];
            commandPoint.type =
                AdvMotion::PathIntplLookaheadSegmentType::Linear;
            commandPoint.data.linear.axisCount = 2;
            commandPoint.data.linear.axis[0] = 1;
            commandPoint.data.linear.axis[1] = 4;
            commandPoint.data.linear.target[0] = targets[point][0];
            commandPoint.data.linear.target[1] = targets[point][1];
            commandPoint.data.linear.smoothRadius =
                point + 1 < pointCount ? 10.0 : 0.0;
        }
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
        axes.axis[1] = 4;
        result = coreMotion.motion->Wait(&axes);
    }

    bool stopped = false;
    AdvMotion::PathIntplLookaheadStatus status{};
    for (unsigned int elapsed = 0;
         result == 0 && elapsed <= 50000;
         elapsed += 100) {
        result = advancedMotion.advMotion->GetPathIntplLookaheadStatus(
            channel, &status);
        if (result != 0 ||
            status.state == AdvMotion::PathIntplLookaheadState::Stopped) {
            stopped = result == 0;
            break;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }

    const int freeResult =
        advancedMotion.advMotion->FreePathIntplLookaheadBuffer(channel);
    if (result != 0) {
        return result;
    }
    if (freeResult != 0) {
        return freeResult;
    }
    return stopped ? 0 : -1;
}
