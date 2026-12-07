#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: For every path segment, use a Trapezoidal
// profile with velocity 1000 axis units per second and equal acceleration and
// deceleration of 2000 axis units per second squared. Use a Trapezoidal
// angle-correction profile with velocity 1000 and equal acceleration and
// deceleration of 1800. Both profiles start and end at zero velocity.

// The caller must initialize both modules and prepare Axes 8, 9, 0, and 1.
// SetSingleTurn takes encoder pulses; the evaluation axis uses one user-angle
// unit per pulse, so encoderCount 360 represents one 360-degree turn. Returns
// 0 on success, a native WMX3 error code on API failure, or -1 on status
// timeout.

int RunCanonicalTask68(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int channel = 0;
    constexpr int rotationalAxis = 0;
    constexpr unsigned int singleTurnEncoderCount = 360U;
    constexpr unsigned int pointCount = 5;
    constexpr double targets[pointCount][2] = {
        {50.0, 50.0},
        {100.0, 100.0},
        {150.0, 150.0},
        {200.0, 200.0},
        {300.0, 300.0},
    };
    constexpr double centers[pointCount][2] = {
        {0.0, 0.0},
        {20.0, 20.0},
        {0.0, 0.0},
        {40.0, 40.0},
        {0.0, 0.0},
    };

    advancedMotion.advMotion->FreePathIntplWithRotationBuffer(channel);
    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    int result = advancedMotion.advMotion->CreatePathIntplWithRotationBuffer(
        channel, 1000);

    bool singleTurnEnabled = false;
    AdvMotion::PathIntplWithRotationConfiguration configuration{};
    configuration.axis[0] = 8;
    configuration.axis[1] = 9;
    configuration.rotationalAxis = rotationalAxis;
    configuration.disableXYRotationalMotion = 0;
    configuration.centerOfRotation[0] = 30.0;
    configuration.centerOfRotation[1] = 30.0;
    configuration.enableConstProfile = 1;
    configuration.angleCorrectionMinimumAngle = 0.01;
    configuration.enableZAxis = 1;
    configuration.zAxis = 1;
    configuration.angleCorrectionProfile.type = ProfileType::Trapezoidal;
    configuration.angleCorrectionProfile.velocity = 1000.0;
    configuration.angleCorrectionProfile.acc = 1800.0;
    configuration.angleCorrectionProfile.dec = 1800.0;

    result = advancedMotion.advMotion->SetPathIntplWithRotationConfiguration(
        channel, &configuration);
    if (result == 0) {
        result = coreMotion.config->SetSingleTurn(
            rotationalAxis, true, singleTurnEncoderCount);
        singleTurnEnabled = result == 0;
    }

    AdvMotion::PathIntplWithRotationCommand path{};
    if (result == 0) {
        path.numPoints = pointCount;
        for (unsigned int point = 0; point < pointCount; ++point) {
            const bool circular = point == 1 || point == 3;
            auto& commandPoint = path.point[point];
            commandPoint.type = circular
                ? AdvMotion::PathIntplSegmentType::Circular
                : AdvMotion::PathIntplSegmentType::Linear;
            commandPoint.target[0] = targets[point][0];
            commandPoint.target[1] = targets[point][1];
            commandPoint.zAxisTarget = 25.0 * (point + 1);
            if (circular) {
                commandPoint.direction = 1;
                commandPoint.centerPos[0] = centers[point][0];
                commandPoint.centerPos[1] = centers[point][1];
            }
        }
        path.point[0].profile.type = ProfileType::Trapezoidal;
        path.point[0].profile.velocity = 1000.0;
        path.point[0].profile.acc = 2000.0;
        path.point[0].profile.dec = 2000.0;

        result = advancedMotion.advMotion->AddPathIntplWithRotationCommand(
            channel, &path);
    }
    if (result == 0) {
        result =
            advancedMotion.advMotion->StartPathIntplWithRotation(channel);
    }
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }

    bool idle = false;
    AdvMotion::PathIntplWithRotationStatus status{};
    constexpr unsigned int statusPollMs = 100;
    constexpr unsigned int statusTimeoutMs = 60000;
    for (unsigned int elapsed = 0;
         result == 0 && elapsed < statusTimeoutMs;
         elapsed += statusPollMs) {
        result = advancedMotion.advMotion->GetPathIntplWithRotationStatus(
            channel, &status);
        if (result != 0 ||
            status.state == AdvMotion::PathIntplWithRotationState::Idle) {
            idle = result == 0;
            break;
        }
        std::this_thread::sleep_for(
            std::chrono::milliseconds(statusPollMs));
    }
    if (result == 0 && !idle) {
        result = -1;
    }

    const int freeResult =
        advancedMotion.advMotion->FreePathIntplWithRotationBuffer(channel);
    int restoreResult = 0;
    if (singleTurnEnabled) {
        restoreResult = coreMotion.config->SetSingleTurn(
            rotationalAxis, false, singleTurnEncoderCount);
    }

    if (result != 0) {
        return result;
    }
    if (freeResult != 0) {
        return freeResult;
    }
    if (restoreResult != 0) {
        return restoreResult;
    }
    return 0;
}
