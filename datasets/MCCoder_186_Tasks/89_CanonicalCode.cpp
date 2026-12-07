#include "CoreMotionApi.h"
#include "EventApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

namespace {

int WaitForTask89NextCycle(CoreMotion& coreMotion) {
    CoreMotionStatus status{};
    int result = coreMotion.GetStatus(&status);
    if (result != 0) {
        return result;
    }
    const auto initialCycle = status.cycleCounter[0];
    const auto deadline = std::chrono::steady_clock::now() + std::chrono::seconds(2);
    while (std::chrono::steady_clock::now() < deadline) {
        result = coreMotion.GetStatus(&status);
        if (result != 0) {
            return result;
        }
        if (status.cycleCounter[0] != initialCycle) {
            return 0;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(1));
    }
    return -1;
}

}  // namespace

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The PSO channel is stopped on every exit path after this function starts it.
// Returns 0 on success, -1 if WMX3 reports an unexpected PSO data count, or a
// native WMX3 error code.
int RunCanonicalTask89(EventControl& eventControl,
                       CoreMotion& coreMotion) {
    constexpr unsigned int channel = 0U;
    constexpr int axis = 9;
    constexpr int pointCount = 3;
    double comparisonValues[pointCount] = {11.0, 22.0, 33.0};

    EventControl::PSOStatus status{};
    int result = eventControl.GetPSOStatus(channel, &status);
    if (result == 0 && status.enabled != 0) {
        result = eventControl.StopPSO(channel);
        if (result == 0) {
            result = WaitForTask89NextCycle(coreMotion);
        }
    }
    if (result != 0) {
        return result;
    }

    EventControl::ComparatorSource comparator{};
    comparator.sourceType = EventControl::ComparatorSourceType::PosCommand;
    comparator.axis = axis;

    EventControl::PSOOutput output{};
    output.outputType = EventControl::PSOOutputType::IOOutput;
    output.byteAddress = 2;
    output.bitAddress = 1;
    output.invert = 0;

    result = eventControl.SetPSOConfig(
        channel,
        EventControl::ComparisonType::LessThan,
        &comparator,
        &output,
        0.0);
    if (result == 0) {
        result = WaitForTask89NextCycle(coreMotion);
        if (result == 0) {
            result = eventControl.SetPSOMultipleData(
            channel, pointCount, comparisonValues);
        }
    }

    int configuredPointCount = 0;
    if (result == 0) {
        result = WaitForTask89NextCycle(coreMotion);
        if (result == 0) {
            result = eventControl.GetPSODataCount(
            channel, &configuredPointCount);
        }
    }
    if (result == 0 && configuredPointCount != pointCount) {
        result = -1;
    }

    bool started = false;
    if (result == 0) {
        result = eventControl.StartPSO(channel);
        started = result == 0;
    }

    Motion::PosCommand move{};
    move.axis = axis;
    move.target = 44.0;
    move.profile.type = ProfileType::Trapezoidal;
    move.profile.velocity = 1500.0;
    move.profile.acc = 15000.0;
    move.profile.dec = 15000.0;
    move.profile.startingVelocity = 0.0;
    move.profile.endVelocity = 0.0;

    if (result == 0) {
        result = coreMotion.motion->StartPos(&move);
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }

    int stopResult = 0;
    if (started) {
        stopResult = eventControl.StopPSO(channel);
    }
    return result != 0 ? result : stopResult;
}
