#include "CoreMotionApi.h"
#include "EventApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Every PSO channel successfully started here is stopped on every subsequent
// exit path. Returns 0 on success, -1 if WMX3 reports an unexpected PSO data
// count, or a native WMX3 error code.
int RunCanonicalTask90(EventControl& eventControl,
                       CoreMotion& coreMotion) {
    constexpr unsigned int channelCount = 3U;
    constexpr int pointCount = 3;
    const EventControl::ComparisonType::T comparisons[channelCount] = {
        EventControl::ComparisonType::Equal,
        EventControl::ComparisonType::PositiveDirection,
        EventControl::ComparisonType::NegativeDirection,
    };
    double comparisonValues[pointCount] = {12.0, 24.0, 36.0};

    EventControl::ComparatorSource comparator{};
    comparator.sourceType = EventControl::ComparatorSourceType::PosCommand;
    comparator.axis = 2;

    auto retryWhileSettingsApply = [](auto&& operation) {
        constexpr int settingsStillApplying = 1557;
        constexpr unsigned int maxSettingAttempts = 20U;
        int operationResult = 0;
        for (unsigned int attempt = 0;
             attempt < maxSettingAttempts;
             ++attempt) {
            operationResult = operation();
            if (operationResult != settingsStillApplying) {
                break;
            }
            if (attempt + 1U < maxSettingAttempts) {
                // WMX3 requires at least one communication cycle before the
                // next setting change. Retry only its documented transient.
                std::this_thread::sleep_for(std::chrono::milliseconds(10));
            }
        }
        return operationResult;
    };

    int result = 0;
    bool started[channelCount]{};

    for (unsigned int channel = 0;
         channel < channelCount && result == 0;
         ++channel) {
        EventControl::PSOStatus status{};
        result = eventControl.GetPSOStatus(channel, &status);
        if (result == 0 && status.enabled != 0) {
            result = retryWhileSettingsApply(
                [&]() { return eventControl.StopPSO(channel); });
            if (result == 0) {
                std::this_thread::sleep_for(std::chrono::milliseconds(10));
            }
        }

        EventControl::PSOOutput output{};
        output.outputType = EventControl::PSOOutputType::IOOutput;
        output.byteAddress = 3;
        output.bitAddress = static_cast<unsigned char>(channel);
        output.invert = 0;

        if (result == 0) {
            result = retryWhileSettingsApply([&]() {
                return eventControl.SetPSOConfig(
                    channel,
                    comparisons[channel],
                    &comparator,
                    &output,
                    0.0);
            });
        }
        if (result == 0) {
            std::this_thread::sleep_for(std::chrono::milliseconds(10));
            result = retryWhileSettingsApply([&]() {
                return eventControl.SetPSOMultipleData(
                    channel, pointCount, comparisonValues);
            });
        }

        int configuredPointCount = 0;
        if (result == 0) {
            std::this_thread::sleep_for(std::chrono::milliseconds(10));
            result = retryWhileSettingsApply([&]() {
                return eventControl.GetPSODataCount(
                    channel, &configuredPointCount);
            });
        }
        if (result == 0 && configuredPointCount != pointCount) {
            result = -1;
        }
    }

    for (unsigned int channel = 0;
         channel < channelCount && result == 0;
         ++channel) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
        result = retryWhileSettingsApply(
            [&]() { return eventControl.StartPSO(channel); });
        if (result == 0) {
            started[channel] = true;
        }
    }

    Motion::PosCommand move{};
    move.axis = 2;
    move.target = 48.0;
    move.profile.type = ProfileType::Trapezoidal;
    move.profile.velocity = 1000.0;
    move.profile.acc = 10000.0;
    move.profile.dec = 10000.0;
    move.profile.startingVelocity = 0.0;
    move.profile.endVelocity = 0.0;

    if (result == 0) {
        result = coreMotion.motion->StartPos(&move);
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(move.axis);
    }

    int stopResult = 0;
    for (unsigned int channel = 0; channel < channelCount; ++channel) {
        if (started[channel]) {
            const int channelResult = retryWhileSettingsApply(
                [&]() { return eventControl.StopPSO(channel); });
            if (stopResult == 0) {
                stopResult = channelResult;
            }
        }
    }

    return result != 0 ? result : stopResult;
}
