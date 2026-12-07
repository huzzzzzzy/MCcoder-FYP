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

// Completed task specification: Apply 10000 axis units per second squared
// during both acceleration and deceleration. Use a velocity of 1000 axis
// units per second. Start the motion from rest and finish at zero velocity.

// Selects the relative move for Axis 5 from the state of output bit 3.4. The
// caller must initialize both modules and prepare Axis 5 first.

int RunCanonicalTask83(ApiBuffer& apiBuffer, CoreMotion& coreMotion) {
    constexpr int axis = 5;
    constexpr unsigned int channel = 0U;
    constexpr unsigned int bufferSize = 3U * 1024U * 1024U;

    int result = apiBuffer.CreateApiBuffer(channel, bufferSize);
    if (result != 0) {
        return result;
    }

    result = apiBuffer.StartRecordBufferChannel(channel);
    if (result != 0) {
        const int freeResult = apiBuffer.FreeApiBuffer(channel);
        return result != 0 ? result : freeResult;
    }

    ApiBufferCondition condition{};
    condition.bufferConditionType = ApiBufferConditionType::IOOutput;
    condition.arg.ioOutput.byteAddress = 3U;
    condition.arg.ioOutput.bitAddress = 4U;
    condition.arg.ioOutput.invert = 0U;

    Motion::PosCommand command{};
    command.axis = axis;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    result = apiBuffer.FlowIf(&condition);
    if (result == 0) {
        command.target = 200.0;
        result = coreMotion.motion->StartMov(&command);
    }
    if (result == 0) {
        result = apiBuffer.FlowElse();
    }
    if (result == 0) {
        command.target = -140.0;
        result = coreMotion.motion->StartMov(&command);
    }
    if (result == 0) {
        result = apiBuffer.FlowEndIf();
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }

    const int endRecordResult = apiBuffer.EndRecordBufferChannel();
    if (result == 0) {
        result = endRecordResult;
    }

    ApiBufferOptions options{};
    if (result == 0) {
        result = apiBuffer.GetOptions(channel, &options);
    }
    if (result == 0) {
        options.stopOnError = true;
        options.stopOnLastBlock = true;
        result = apiBuffer.SetOptions(channel, &options);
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
        result = coreMotion.motion->Wait(axis);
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
