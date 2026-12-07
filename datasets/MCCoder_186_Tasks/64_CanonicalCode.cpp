// Revision: group64-continuous-paths-20261023; continuous42; listed arc coordinates are pass-through points.
#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"
#include <chrono>
#include <cmath>
#include <iostream>
#include <stdexcept>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The WMX3 3D path sample uses 2000-unit acceleration/deceleration for this
// geometry. The reverse command is derived segment-by-segment so each circular
// segment reuses its original intermediate point in the opposite direction.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask64(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr unsigned int pointCount = 21;
    constexpr double targets[3][pointCount] = {
        {90, 100, 100, 90, 10, 0, 0, 90, 100, 100, 90, 10, 0, 0, 0, 0, 0, 0, 0, 0, 0},
        {0, 10, 90, 100, 100, 90, 0, 0, 0, 0, 0, 0, 0, 0, 90, 100, 100, 90, 10, 0, 0},
        {0, 0, 0, 0, 0, 0, 0, 0, -10, -90, -100, -100, -90, 0, 0, -10, -90, -100, -100, -90, 0},
    };
    constexpr double intermediate[3][pointCount] = {
        {0, 97.071, 0, 97.071, 0, 2.929, 0, 0, 97.071, 0, 97.071, 0, 2.929, 0, 0, 0, 0, 0, 0, 0, 0},
        {0, 2.929, 0, 97.071, 0, 97.071, 0, 0, 0, 0, 0, 0, 0, 0, 0, 97.071, 0, 97.071, 0, 2.929, 0},
        {0, 0, 0, 0, 0, 0, 0, 0, -2.929, 0, -97.071, 0, -97.071, 0, 0, -2.929, 0, -97.071, 0, -97.071, 0},
    };
    constexpr bool circular[pointCount] = {
        false, true, false, true, false, true, false,
        false, true, false, true, false, true, false,
        false, true, false, true, false, true, false,
    };

    AdvMotion::PathIntpl3DCommand path{};
    path.axis[0] = 4;
    path.axis[1] = 5;
    path.axis[2] = 2;
    path.enableConstProfile = 1;
    path.numPoints = 42U;
    path.profile[0].type = ProfileType::Trapezoidal;
    path.profile[0].velocity = 300.0;
    path.profile[0].acc = 2000.0;
    path.profile[0].dec = 2000.0;
    path.profile[0].startingVelocity = 0.0;
    path.profile[0].endVelocity = 0.0;

    for (unsigned int point = 0; point < pointCount; ++point) {
        path.type[point] = circular[point]
            ? AdvMotion::PathIntplSegmentType::Circular
            : AdvMotion::PathIntplSegmentType::Linear;
        for (unsigned int dimension = 0; dimension < 3; ++dimension) {
            path.target[dimension][point] = targets[dimension][point];
            if (circular[point]) path.circleIntermediateTarget[dimension][point] = intermediate[dimension][point];
        }
    }
    for (unsigned int reversePoint = 0; reversePoint < pointCount; ++reversePoint) {
        const unsigned int originalSegment = pointCount - 1 - reversePoint;
        const unsigned int point = pointCount + reversePoint;
        path.type[point] = circular[originalSegment]
            ? AdvMotion::PathIntplSegmentType::Circular
            : AdvMotion::PathIntplSegmentType::Linear;
        for (unsigned int dimension = 0; dimension < 3; ++dimension) {
            path.target[dimension][point] = originalSegment == 0
                ? 0.0 : targets[dimension][originalSegment - 1];
            if (circular[originalSegment]) path.circleIntermediateTarget[dimension][point] = intermediate[dimension][originalSegment];
        }
    }
    AxisSelection axes{};
    axes.axisCount = 3;
    axes.axis[0] = 4; axes.axis[1] = 5; axes.axis[2] = 2;
    const auto deadline = std::chrono::steady_clock::now() + std::chrono::seconds(30);
    const auto remaining = [&]() -> unsigned int {
        const auto ms = std::chrono::duration_cast<std::chrono::milliseconds>(
            deadline - std::chrono::steady_clock::now()).count();
        if (ms <= 0) throw std::runtime_error("Task64 continuous path completion timed out");
        return static_cast<unsigned int>(ms);
    };
    int result = advancedMotion.advMotion->StartPathIntpl3DPos(&path);
    if (result != 0) return result;
    result = coreMotion.motion->Wait(&axes, remaining());
    if (result != 0) return result;
    while (true) {
        remaining();
        CoreMotionStatus status{};
        result = coreMotion.GetStatus(&status);
        if (result != 0) return result;
        bool complete = true;
        for (int axis : {4, 5, 2}) {
            const auto& state = status.axesStatus[axis];
            if (state.ampAlarm || state.servoOffline || !state.servoOn || state.followingErrorAlarm)
                throw std::runtime_error("Task64 axis alarm, offline or servo-off");
            complete = complete && state.opState == OperationState::Idle && std::abs(state.posCmd) <= 0.001;
        }
        if (complete) break;
        std::this_thread::yield();
    }
    std::cout << "Task64 continuous_42_segments_complete\n";
    if (remaining() <= 50) throw std::runtime_error("Task64 final hold would exceed deadline");
    std::this_thread::sleep_for(std::chrono::milliseconds(50));
    std::cout << "task_final_hold_complete\n";
    return 0;
}
