#include "ApiBufferApi.h"
#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Repeats the +150/-150 relative-move pair through auto rewind for 0.5 s.
// The caller must initialize both modules and prepare Axis 5 first.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask82(ApiBuffer& apiBuffer, CoreMotion& coreMotion) {
    constexpr int axis = 5;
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
    command.axis = axis;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1500.0;
    command.profile.acc = defaultAcceleration;
    command.profile.dec = defaultAcceleration;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    command.target = 150.0;
    result = coreMotion.motion->StartMov(&command);
    if (result == 0) {
        result = apiBuffer.Wait(axis);
    }

    if (result == 0) {
        command.target = -150.0;
        result = coreMotion.motion->StartMov(&command);
    }
    if (result == 0) {
        result = apiBuffer.Wait(axis);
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
        options.autoRewind = true;
        options.stopOnError = true;
        result = apiBuffer.SetOptions(channel, &options);
    }

    bool executionAttempted = false;
    if (result == 0) {
        executionAttempted = true;
        result = apiBuffer.Execute(channel);
    }
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(500));
    }

    int haltResult = 0;
    if (executionAttempted) {
        haltResult = apiBuffer.Halt(channel);
    }

    ApiBufferStatus status{};
    int statusResult = 0;
    if (executionAttempted && haltResult == 0) {
        statusResult = apiBuffer.GetStatus(channel, &status);
    }

    int motionWaitResult = 0;
    if (result == 0 && haltResult == 0 && statusResult == 0 &&
        status.errorCount == 0) {
        motionWaitResult = coreMotion.motion->Wait(axis);
    }
    const int freeResult = apiBuffer.FreeApiBuffer(channel);

    if (result != 0) {
        return result;
    }
    if (haltResult != 0) {
        return haltResult;
    }
    if (statusResult != 0) {
        return statusResult;
    }
    if (status.errorCount > 0) {
        return status.errorLog[0].errorCode;
    }
    if (motionWaitResult != 0) {
        return motionWaitResult;
    }
    return freeResult;
}
