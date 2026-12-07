#include "ApiBufferApi.h"
#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

namespace {

int WaitForApiBufferToDrain(ApiBuffer& apiBuffer, unsigned int channel) {
    constexpr int maxPollCount = 1000;
    ApiBufferStatus status{};

    for (int poll = 0; poll < maxPollCount; ++poll) {
        const int result = apiBuffer.GetStatus(channel, &status);
        if (result != 0) {
            return result;
        }
        if (status.errorCount > 0) {
            return status.errorLog[0].errorCode;
        }
        if (status.remainingBlockCount == 0 &&
            status.execBlockCount >= status.blockCount) {
            return 0;
        }
        if (status.state == ApiBufferState::Stop) {
            return -1;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    return -1;
}

}  // namespace

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Use a velocity of 1000 axis units per second. Start the motion
// from rest and finish at zero velocity.

// The caller must initialize both modules and prepare Axes 6 and 8 first.
// Returns 0 on success, -1 on incomplete/stopped buffer execution, or a native
// WMX3 error code.

int RunCanonicalTask36(ApiBuffer& apiBuffer, CoreMotion& coreMotion) {
    constexpr unsigned int channel = 0U;
    constexpr unsigned int bufferSize = 3U * 1024U * 1024U;
    constexpr double defaultAcceleration = 10000.0;

    int result = apiBuffer.CreateApiBuffer(channel, bufferSize);
    if (result != 0) {
        return result;
    }

    result = apiBuffer.StartRecordBufferChannel(channel);
    if (result != 0) {
        const int freeResult = apiBuffer.FreeApiBuffer(channel);
        return result != 0 ? result : freeResult;
    }

    Motion::PosCommand command{};
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = defaultAcceleration;
    command.profile.dec = defaultAcceleration;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    command.axis = 6;
    command.target = 150.0;
    result = coreMotion.motion->StartPos(&command);
    if (result == 0) {
        result = coreMotion.motion->Wait(6);
    }

    if (result == 0) {
        command.axis = 8;
        command.target = 180.0;
        result = coreMotion.motion->StartPos(&command);
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(8);
    }

    const int endRecordResult = apiBuffer.EndRecordBufferChannel();
    if (result == 0) {
        result = endRecordResult;
    }

    bool executionAttempted = false;
    if (result == 0) {
        executionAttempted = true;
        result = apiBuffer.Execute(channel);
    }
    if (result == 0) {
        result = WaitForApiBufferToDrain(apiBuffer, channel);
    }

    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 6;
        axes.axis[1] = 8;
        result = coreMotion.motion->Wait(&axes);
    }

    int haltResult = 0;
    if (executionAttempted) {
        haltResult = apiBuffer.Halt(channel);
    }
    const int freeResult = apiBuffer.FreeApiBuffer(channel);

    if (result != 0) {
        return result;
    }
    if (haltResult != 0) {
        return haltResult;
    }
    return freeResult;
}
