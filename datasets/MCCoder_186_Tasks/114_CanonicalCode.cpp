#include "AdvancedMotionApi.h"
#include "ApiBufferApi.h"
#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

namespace {

// WMX3 3.7 configures the master and slave tables separately.
int ConfigureAndStartTaskEcam37(AdvSync& sync, int channel,
                               AdvSync::ECAMMasterData& master,
                               AdvSync::ECAMSlaveData& slave) {
    slave.masterChannel = channel;
    int result = sync.SetECAMMaster(channel, &master);
    if (result != 0) {
        return result;
    }
    result = sync.SetECAMSlave(channel, &slave);
    if (result == 0) {
        result = sync.StartECAM(channel);
    }
    if (result != 0) {
        sync.ClearECAMSlave(channel);
        sync.ClearECAMMaster(channel);
    }
    return result;
}

int StopAndClearTaskEcam37(AdvSync& sync, int channel) {
    const int stopResult = sync.StopECAM(channel);
    if (stopResult != 0) {
        return stopResult;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(20));
    const int slaveResult = sync.ClearECAMSlave(channel);
    const int masterResult = sync.ClearECAMMaster(channel);
    return slaveResult != 0 ? slaveResult : masterResult;
}

}  // namespace

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

namespace {

int WaitForTask114ApiBuffer(ApiBuffer& apiBuffer, unsigned int channel) {
    ApiBufferStatus status{};
    for (unsigned int poll = 0; poll < 1000U; ++poll) {
        const int result = apiBuffer.GetStatus(channel, &status);
        if (result != 0) {
            return result;
        }
        if (status.errorCount > 0) {
            return status.errorLog[0].errorCode;
        }
        if (status.remainingBlockCount <= 0) {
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

// Completed task specification: Use equal acceleration and deceleration of
// 10000 axis units per second squared for the path, all three buffered moves,
// the move to -100, and the final move to 300. For the three buffered moves,
// use starting velocities of 0, 1000, and 2000 and ending velocities of 1000,
// 2000, and 0, respectively. All other position-profile boundary velocities
// are zero, and all position profiles are Trapezoidal. Use the master-axis
// command position as the E-CAM source and do not use a clutch.

// The API buffer and E-CAM channel are released on all applicable paths.
// Returns 0 on success, -1 on API-buffer timeout, or a WMX3 error code.

int RunCanonicalTask114(AdvancedMotion& advancedMotion,
                        ApiBuffer& apiBuffer,
                        CoreMotion& coreMotion) {
    constexpr unsigned int pathPointCount = 6U;
    constexpr double pathTargets[2][pathPointCount] = {
        {-40.0, 10.0, -40.0, 10.0, -40.0, 10.0},
        {-30.0, -50.0, -70.0, -90.0, -110.0, -130.0},
    };
    constexpr double smoothRadii[pathPointCount] = {
        10.0, 20.0, 30.0, 40.0, 50.0, 0.0,
    };

    AdvMotion::PathIntplCommand path{};
    path.axis[0] = 4;
    path.axis[1] = 6;
    path.enableConstProfile = 1;
    path.enableAutoSmooth = 1;
    path.numPoints = pathPointCount;
    path.profile[0].type = ProfileType::Trapezoidal;
    path.profile[0].velocity = 1000.0;
    path.profile[0].acc = 10000.0;
    path.profile[0].dec = 10000.0;
    for (unsigned int point = 0; point < pathPointCount; ++point) {
        path.type[point] = AdvMotion::PathIntplSegmentType::Linear;
        path.target[0][point] = pathTargets[0][point];
        path.target[1][point] = pathTargets[1][point];
        path.autoSmoothRadius[point] = smoothRadii[point];
    }

    int result = advancedMotion.advMotion->StartPathIntplPos(&path);
    if (result != 0) {
        return result;
    }
    AxisSelection pathAxes{};
    pathAxes.axisCount = 2;
    pathAxes.axis[0] = 4;
    pathAxes.axis[1] = 6;
    result = coreMotion.motion->Wait(&pathAxes);
    if (result != 0) {
        return result;
    }

    constexpr unsigned int bufferChannel = 0U;
    constexpr unsigned int bufferSize = 3U * 1024U * 1024U;
    result = apiBuffer.CreateApiBuffer(bufferChannel, bufferSize);
    if (result != 0) {
        return result;
    }

    bool recording = false;
    bool executionAttempted = false;
    result = apiBuffer.StartRecordBufferChannel(bufferChannel);
    recording = result == 0;

    Motion::PosCommand bufferedMove{};
    bufferedMove.axis = 4;
    bufferedMove.target = 111.0;
    bufferedMove.profile.type = ProfileType::Trapezoidal;
    bufferedMove.profile.velocity = 1000.0;
    bufferedMove.profile.acc = 10000.0;
    bufferedMove.profile.dec = 10000.0;
    bufferedMove.profile.startingVelocity = 0.0;
    bufferedMove.profile.endVelocity = 1000.0;
    if (result == 0) {
        result = coreMotion.motion->StartPos(&bufferedMove);
    }

    ApiBufferCondition remainingTime{};
    remainingTime.bufferConditionType = ApiBufferConditionType::RemainingTime;
    remainingTime.arg.remainingTime.axis = 4;
    remainingTime.arg.remainingTime.timeMilliseconds = 8.0;
    if (result == 0) {
        result = apiBuffer.Wait(&remainingTime);
    }

    bufferedMove.target = 222.0;
    bufferedMove.profile.velocity = 2000.0;
    bufferedMove.profile.startingVelocity = 1000.0;
    bufferedMove.profile.endVelocity = 2000.0;
    if (result == 0) {
        result = coreMotion.motion->StartPos(&bufferedMove);
    }

    remainingTime.arg.remainingTime.timeMilliseconds = 9.0;
    if (result == 0) {
        result = apiBuffer.Wait(&remainingTime);
    }

    bufferedMove.target = 333.0;
    bufferedMove.profile.velocity = 3000.0;
    bufferedMove.profile.startingVelocity = 2000.0;
    bufferedMove.profile.endVelocity = 0.0;
    if (result == 0) {
        result = coreMotion.motion->StartPos(&bufferedMove);
    }
    if (result == 0) {
        result = apiBuffer.Wait(bufferedMove.axis);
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
        options.stopOnLastBlock = true;
        result = apiBuffer.SetOptions(bufferChannel, &options);
    }
    if (result == 0) {
        executionAttempted = true;
        result = apiBuffer.Execute(bufferChannel);
    }
    if (result == 0) {
        result = WaitForTask114ApiBuffer(apiBuffer, bufferChannel);
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(bufferedMove.axis);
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

    Motion::PosCommand masterMove{};
    masterMove.axis = 4;
    masterMove.target = -100.0;
    masterMove.profile.type = ProfileType::Trapezoidal;
    masterMove.profile.velocity = 1000.0;
    masterMove.profile.acc = 10000.0;
    masterMove.profile.dec = 10000.0;
    masterMove.profile.startingVelocity = 0.0;
    masterMove.profile.endVelocity = 0.0;
    result = coreMotion.motion->StartPos(&masterMove);
    if (result == 0) {
        result = coreMotion.motion->Wait(masterMove.axis);
    }
    if (result != 0) {
        return result;
    }

    constexpr unsigned int ecamPointCount = 7U;
    constexpr double masterPositions[ecamPointCount] = {
        -100.0, -50.0, 0.0, 50.0, 100.0, 150.0, 250.0,
    };
    constexpr double slavePositions[ecamPointCount] = {
        100.0, 150.0, 100.0, 50.0, 100.0, 50.0, 150.0,
    };
    AdvSync::ECAMMasterData ecamMaster{};
    AdvSync::ECAMSlaveData ecamSlave{};
    ecamSlave.axisSelection.axisCount = 1;
    ecamMaster.axis = 4;
    ecamSlave.axisSelection.axis[0] = 6;
    ecamMaster.numPoints = ecamPointCount;
    ecamSlave.numPoints = ecamPointCount;
    ecamSlave.option.type = AdvSync::ECAMType::Normal;
    ecamMaster.option.source.type = AdvSync::ECAMSourceType::MasterCommandPos;
    ecamSlave.option.clutch.type = AdvSync::ECAMClutchType::None;
    ecamSlave.option.clutch.simpleCatchUpVelocity = 1000.0;
    ecamSlave.option.clutch.simpleCatchUpAcc = 10000.0;
    for (unsigned int point = 0; point < ecamPointCount; ++point) {
        ecamMaster.pos[point] = masterPositions[point];
        ecamSlave.pos[point] = slavePositions[point];
    }

    constexpr int ecamChannel = 0;
    result = ConfigureAndStartTaskEcam37(*advancedMotion.advSync, ecamChannel, ecamMaster, ecamSlave);
    if (result != 0) {
        return result;
    }

    masterMove.target = 300.0;
    result = coreMotion.motion->StartPos(&masterMove);
    if (result == 0) {
        result = coreMotion.motion->Wait(masterMove.axis);
    }
    const int stopEcamResult =
        StopAndClearTaskEcam37(*advancedMotion.advSync, ecamChannel);
    if (stopEcamResult == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(20));
    }
    return result != 0 ? result : stopEcamResult;
}
