#include "ApiBufferApi.h"
#include "CoreMotionApi.h"
#include "EventApi.h"
#include "IOApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

namespace {

int WaitForTask112ApiBuffer(ApiBuffer& apiBuffer, unsigned int channel) {
    ApiBufferStatus status{};
    for (unsigned int poll = 0; poll < 1000U; ++poll) {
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
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    return -1;
}

}  // namespace

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity. Use a velocity of
// 1000 axis units per second for the initial buffered Axis 2 move.

// The API buffer, Event 5, and temporary high output state are cleaned up on
// every applicable exit path. Returns 0 on success, -1 on API-buffer timeout,
// or a WMX3 error code.

int RunCanonicalTask112(ApiBuffer& apiBuffer,
                        EventControl& eventControl,
                        IO& io,
                        CoreMotion& coreMotion) {
    // Keep this task's queue separate from the shared default test channel.
    constexpr unsigned int bufferChannel = 112U;
    constexpr unsigned int bufferSize = 3U * 1024U * 1024U;
    constexpr int axis = 2;

    int result = apiBuffer.CreateApiBuffer(bufferChannel, bufferSize);
    if (result != 0) {
        return result;
    }

    bool recording = false;
    bool executionAttempted = false;
    result = apiBuffer.StartRecordBufferChannel(bufferChannel);
    recording = result == 0;

    Motion::PosCommand bufferedMove{};
    bufferedMove.axis = axis;
    bufferedMove.target = 150.0;
    bufferedMove.profile.type = ProfileType::Trapezoidal;
    bufferedMove.profile.velocity = 1000.0;
    bufferedMove.profile.acc = 10000.0;
    bufferedMove.profile.dec = 10000.0;
    bufferedMove.profile.startingVelocity = 0.0;
    bufferedMove.profile.endVelocity = 0.0;

    if (result == 0) {
        result = coreMotion.motion->StartPos(&bufferedMove);
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }

    int endRecordResult = 0;
    if (recording) {
        endRecordResult = apiBuffer.EndRecordBufferChannel();
        recording = false;
        if (result == 0) {
            result = endRecordResult;
        }
    }

    ApiBufferOptions options{};
    if (result == 0) {
        result = apiBuffer.GetOptions(bufferChannel, &options);
    }
    if (result == 0) {
        options.stopOnError = true;
        options.autoRewind = false;
        options.stopOnLastBlock = false;
        result = apiBuffer.SetOptions(bufferChannel, &options);
    }
    if (result == 0) {
        executionAttempted = true;
        result = apiBuffer.Execute(bufferChannel);
    }
    if (result == 0) {
        result = WaitForTask112ApiBuffer(apiBuffer, bufferChannel);
    }
    if (result == 0) {
        // All buffer blocks can finish before the axis reaches its target.
        // Complete the first move before creating the event-driven +260 move.
        result = coreMotion.motion->Wait(axis);
    }

    int haltResult = 0;
    if (executionAttempted) {
        haltResult = apiBuffer.Halt(bufferChannel);
    }
    const int freeBufferResult = apiBuffer.FreeApiBuffer(bufferChannel);
    if (result != 0) {
        return result;
    }
    if (endRecordResult != 0) {
        return endRecordResult;
    }
    if (haltResult != 0) {
        return haltResult;
    }
    if (freeBufferResult != 0) {
        return freeBufferResult;
    }

    // Establish a known false input state before enabling the edge-triggered
    // event, then create Event 5 for the requested Axis 2 relative move.
    result = io.SetOutBit(1, 2, 0);
    if (result != 0) {
        return result;
    }

    IOEventInput eventInput{};
    eventInput.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventInput.input.ioBit.ioSourceType = IOSourceType::Output;
    eventInput.input.ioBit.byteAddress = 1;
    eventInput.input.ioBit.bitAddress = 2;

    CoreMotionEventOutput eventOutput{};
    eventOutput.outputFunction =
        CoreMotionEventOutput::CoreMotionEventOutputType::StartSingleMov;
    eventOutput.output.startSingleMov.axis = axis;
    eventOutput.output.startSingleMov.type = ProfileType::Trapezoidal;
    eventOutput.output.startSingleMov.target = 260.0;
    eventOutput.output.startSingleMov.velocity = 1100.0;
    eventOutput.output.startSingleMov.acc = 10000.0;
    eventOutput.output.startSingleMov.dec = 10000.0;
    eventOutput.output.startSingleMov.startingVelocity = 0.0;
    eventOutput.output.startSingleMov.endVelocity = 0.0;

    constexpr int requestedEventId = 5;
    eventControl.EnableEvent(requestedEventId, 0);
    eventControl.RemoveEvent(requestedEventId);
    std::this_thread::sleep_for(std::chrono::milliseconds(10));

    int eventId = -1;
    result = eventControl.SetEvent(
        &eventId, &eventInput, &eventOutput, requestedEventId);
    const bool eventCreated = result == 0;
    if (result == 0) {
        result = eventControl.EnableEvent(eventId, 1);
    }

    Motion::LinearIntplCommand interpolation{};
    interpolation.axisCount = 2;
    interpolation.axis[0] = 1;
    interpolation.axis[1] = 3;
    interpolation.target[0] = 80.0;
    interpolation.target[1] = 110.0;
    interpolation.profile.type = ProfileType::Trapezoidal;
    interpolation.profile.velocity = 1500.0;
    interpolation.profile.acc = 10000.0;
    interpolation.profile.dec = 10000.0;
    interpolation.profile.startingVelocity = 0.0;
    interpolation.profile.endVelocity = 0.0;
    if (result == 0) {
        result = coreMotion.motion->StartLinearIntplPos(&interpolation);
    }

    bool outputHigh = false;
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
        result = io.SetOutBit(1, 2, 1);
        outputHigh = result == 0;
    }
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(200));
        result = io.SetOutBit(1, 2, 0);
        if (result == 0) {
            outputHigh = false;
        }
    }

    if (result == 0) {
        AxisSelection interpolationAxes{};
        interpolationAxes.axisCount = 2;
        interpolationAxes.axis[0] = 1;
        interpolationAxes.axis[1] = 3;
        result = coreMotion.motion->Wait(&interpolationAxes);
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }

    int resetOutputResult = 0;
    if (outputHigh) {
        resetOutputResult = io.SetOutBit(1, 2, 0);
    }
    int removeEventResult = 0;
    if (eventCreated) {
        removeEventResult = eventControl.RemoveEvent(eventId);
    }

    if (result != 0) {
        return result;
    }
    if (resetOutputResult != 0) {
        return resetOutputResult;
    }
    return removeEventResult;
}
