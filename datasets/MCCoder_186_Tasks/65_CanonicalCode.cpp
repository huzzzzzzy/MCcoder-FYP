#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

#include <chrono>
#include <iostream>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize both modules and prepare Axes 5, 6, and 3.
// SetSingleTurn takes encoder pulses, not user-angle units. The evaluation
// axes used here are configured as one user-angle unit per encoder pulse, so
// encoderCount 360 represents one 360-degree turn.
// Returns 0 on success, a WMX3 error code on API failure, or -1 on timeout.
int RunCanonicalTask65(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int channel = 0;
    constexpr int rotationalAxis = 3;
    constexpr unsigned int singleTurnEncoderCount = 360U;
    constexpr unsigned int pointCount = 4;
    constexpr unsigned int statusPollIntervalMs = 100;
    constexpr unsigned int statusTimeoutMs = 60000;
    constexpr double targets[pointCount][2] = {
        {160.0, 0.0},
        {160.0, 160.0},
        {0.0, 160.0},
        {0.0, 0.0},
    };

    advancedMotion.advMotion->FreePathIntplWithRotationBuffer(channel);
    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    int result = advancedMotion.advMotion->CreatePathIntplWithRotationBuffer(
        channel, 1000);
    if (result != 0) {
        std::cerr << "Task65 CreatePathIntplWithRotationBuffer: "
                  << result << '\n';
        return result;
    }

    bool singleTurnEnabled = false;
    const char* mainOperation = "SetPathIntplWithRotationConfiguration";
    AdvMotion::PathIntplWithRotationConfiguration configuration{};
    configuration.axis[0] = 5;
    configuration.axis[1] = 6;
    configuration.rotationalAxis = rotationalAxis;
    configuration.centerOfRotation[0] = 80.0;
    configuration.centerOfRotation[1] = 80.0;
    configuration.disableXYRotationalMotion = 1;
    configuration.angleCorrectionProfile.type = ProfileType::Trapezoidal;
    configuration.angleCorrectionProfile.velocity = 1000.0;
    configuration.angleCorrectionProfile.acc = 1800.0;
    configuration.angleCorrectionProfile.dec = 1800.0;

    result = advancedMotion.advMotion->SetPathIntplWithRotationConfiguration(
        channel, &configuration);
    if (result == 0) {
        mainOperation = "SetSingleTurn(true)";
        result = coreMotion.config->SetSingleTurn(
            rotationalAxis, true, singleTurnEncoderCount);
        singleTurnEnabled = result == 0;
    }

    AdvMotion::PathIntplWithRotationCommand path{};
    if (result == 0) {
        path.numPoints = pointCount;
        for (unsigned int point = 0; point < pointCount; ++point) {
            path.point[point].type = AdvMotion::PathIntplSegmentType::Linear;
            path.point[point].profile.type = ProfileType::Trapezoidal;
            path.point[point].profile.velocity = 1000.0;
            path.point[point].profile.acc = 2000.0;
            path.point[point].profile.dec = 2000.0;
            path.point[point].target[0] = targets[point][0];
            path.point[point].target[1] = targets[point][1];
        }

        mainOperation = "AddPathIntplWithRotationCommand";
        result = advancedMotion.advMotion->AddPathIntplWithRotationCommand(
            channel, &path);
    }
    if (result == 0) {
        mainOperation = "StartPathIntplWithRotation";
        result = advancedMotion.advMotion->StartPathIntplWithRotation(channel);
    }
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }

    AdvMotion::PathIntplWithRotationStatus status{};
    bool idle = false;
    if (result == 0) {
        for (unsigned int elapsed = 0;
             elapsed <= statusTimeoutMs;
             elapsed += statusPollIntervalMs) {
            mainOperation = "GetPathIntplWithRotationStatus";
            result = advancedMotion.advMotion->GetPathIntplWithRotationStatus(
                channel, &status);
            if (result != 0) {
                break;
            }
            if (status.state ==
                AdvMotion::PathIntplWithRotationState::Idle) {
                idle = true;
                break;
            }
            if (elapsed == statusTimeoutMs) {
                break;
            }
            std::this_thread::sleep_for(
                std::chrono::milliseconds(statusPollIntervalMs));
        }
    }

    const int freeResult =
        advancedMotion.advMotion->FreePathIntplWithRotationBuffer(channel);
    int restoreResult = 0;
    if (singleTurnEnabled) {
        restoreResult = coreMotion.config->SetSingleTurn(
            rotationalAxis, false, singleTurnEncoderCount);
    }

    if (result != 0) {
        std::cerr << "Task65 " << mainOperation << ": " << result << '\n';
        return result;
    }
    if (!idle) {
        return -1;
    }
    if (freeResult != 0) {
        std::cerr << "Task65 FreePathIntplWithRotationBuffer: "
                  << freeResult << '\n';
        return freeResult;
    }
    if (restoreResult != 0) {
        std::cerr << "Task65 SetSingleTurn(false): "
                  << restoreResult << '\n';
        return restoreResult;
    }
    return 0;
}
