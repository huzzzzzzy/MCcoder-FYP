#include "AdvancedMotionApi.h"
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

// SetSingleTurn uses encoder pulses rather than user-angle units. The WMX3
// evaluation axis uses one user-angle unit per pulse, so encoderCount 360
// represents one 360-degree turn. Acceleration and deceleration use the
// matching example-derived values.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask79(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int ecamChannel = 0;
    constexpr int masterAxis = 6;
    constexpr unsigned int encoderCount = 360U;
    constexpr unsigned int pointCount = 5;
    constexpr double masterPositions[pointCount] = {
        0.0, 50.0, 100.0, 150.0, 200.0,
    };
    constexpr double slavePositions[pointCount] = {
        125.0, 75.0, 150.0, 100.0, 180.0,
    };

    int result =
        coreMotion.config->SetSingleTurn(masterAxis, true, encoderCount);
    if (result != 0) {
        return result;
    }

    AdvSync::ECAMMasterData ecamMaster{};
    AdvSync::ECAMSlaveData ecamSlave{};
    ecamSlave.axisSelection.axisCount = 1;
    ecamMaster.axis = masterAxis;
    ecamSlave.axisSelection.axis[0] = 3;
    ecamMaster.numPoints = pointCount;
    ecamSlave.numPoints = pointCount;
    ecamSlave.option.type = AdvSync::ECAMType::Repeat;
    ecamMaster.option.source.type = AdvSync::ECAMSourceType::MasterCommandPos;
    ecamSlave.option.clutch.type = AdvSync::ECAMClutchType::None;
    ecamSlave.option.clutch.simpleCatchUpVelocity = 1000.0;
    ecamSlave.option.clutch.simpleCatchUpAcc = 10000.0;
    for (unsigned int point = 0; point < pointCount; ++point) {
        ecamMaster.pos[point] = masterPositions[point];
        ecamSlave.pos[point] = slavePositions[point];
    }

    result = ConfigureAndStartTaskEcam37(*advancedMotion.advSync, ecamChannel, ecamMaster, ecamSlave);
    if (result != 0) {
        const int restoreResult =
            coreMotion.config->SetSingleTurn(masterAxis, false, encoderCount);
        return result != 0 ? result : restoreResult;
    }

    Motion::PosCommand masterMove{};
    masterMove.axis = masterAxis;
    masterMove.target = 1500.0;
    masterMove.profile.type = ProfileType::Trapezoidal;
    masterMove.profile.velocity = 1000.0;
    masterMove.profile.acc = 10000.0;
    masterMove.profile.dec = 10000.0;
    masterMove.profile.startingVelocity = 0.0;
    masterMove.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&masterMove);
    if (result == 0) {
        result = coreMotion.motion->Wait(masterAxis);
    }

    const int stopResult = StopAndClearTaskEcam37(*advancedMotion.advSync, ecamChannel);
    if (stopResult == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(20));
    }
    const int restoreResult =
        coreMotion.config->SetSingleTurn(masterAxis, false, encoderCount);
    if (result != 0) {
        return result;
    }
    return stopResult != 0 ? stopResult : restoreResult;
}
