#include "ApiBufferApi.h"
#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use Trapezoidal profiles. For the three
// buffered moves, use acceleration and deceleration values of 1000, 10000,
// and 10000 axis units per second squared, respectively. Use starting
// velocities of 0, 1000, and 2000 and ending velocities of 1000, 2000, and 0,
// respectively, so adjacent moves remain velocity-continuous.

// Adjacent profile end/start velocities are matched so the buffered overrides
// remain continuous. Returns 0 on success, otherwise a native WMX3 error
// code.

namespace {

// Buffer execution is asynchronous. An axis Wait immediately after Execute
// can see the old idle state before the first queued motion begins.
int WaitForTask80BufferCompletion(ApiBuffer& apiBuffer, unsigned int channel) {
    const auto deadline = std::chrono::steady_clock::now() +
                          std::chrono::seconds(20);
    while (true) {
        ApiBufferStatus status{};
        const int result = apiBuffer.GetStatus(channel, &status);
        if (result != 0) {
            return result;
        }
        if (status.errorCount > 0) {
            return status.errorLog[0].errorCode;
        }
        if (status.blockCount == 5 && status.remainingBlockCount == 0 &&
            status.execBlockCount >= status.blockCount) {
            return 0;
        }
        if (std::chrono::steady_clock::now() >= deadline) {
            return -1;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(2));
    }
}

}  // namespace

int RunCanonicalTask80(ApiBuffer& apiBuffer, CoreMotion& coreMotion) {
    constexpr unsigned int channel = 0U;
    constexpr unsigned int bufferSize = 3U * 1024U * 1024U;
    constexpr int axis = 3;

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
    command.axis = axis;
    command.target = 111.0;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 1000.0;
    command.profile.dec = 1000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 1000.0;
    result = coreMotion.motion->StartPos(&command);

    ApiBufferCondition condition{};
    condition.bufferConditionType = ApiBufferConditionType::RemainingTime;
    condition.arg.remainingTime.axis = axis;
    condition.arg.remainingTime.timeMilliseconds = 8.0;
    if (result == 0) {
        result = apiBuffer.Wait(&condition);
    }

    command.target = 222.0;
    command.profile.velocity = 2000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 1000.0;
    command.profile.endVelocity = 2000.0;
    if (result == 0) {
        result = coreMotion.motion->StartPos(&command);
    }

    condition.arg.remainingTime.timeMilliseconds = 9.0;
    if (result == 0) {
        result = apiBuffer.Wait(&condition);
    }

    command.target = 333.0;
    command.profile.velocity = 3000.0;
    command.profile.startingVelocity = 2000.0;
    command.profile.endVelocity = 0.0;
    if (result == 0) {
        result = coreMotion.motion->StartPos(&command);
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
        result = WaitForTask80BufferCompletion(apiBuffer, channel);
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(axis, 20000);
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
