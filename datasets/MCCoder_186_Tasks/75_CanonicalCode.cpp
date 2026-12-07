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

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity. Use the
// master-axis command position as the E-CAM source and do not use a clutch.

// A started E-CAM channel is stopped on every subsequent exit path. Returns 0
// on success, otherwise a native WMX3 error code.

int RunCanonicalTask75(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int ecamChannel = 0;
    constexpr unsigned int pointCount = 7U;
    constexpr double masterPositions[pointCount] = {
        -100.0, -50.0, 0.0, 50.0, 100.0, 150.0, 250.0,
    };
    constexpr double slavePositions[pointCount] = {
        100.0, 150.0, 100.0, 50.0, 100.0, 50.0, 150.0,
    };

    Motion::PosCommand masterMove{};
    masterMove.axis = 2;
    masterMove.target = -100.0;
    masterMove.profile.type = ProfileType::Trapezoidal;
    masterMove.profile.velocity = 1000.0;
    masterMove.profile.acc = 10000.0;
    masterMove.profile.dec = 10000.0;

    int result = coreMotion.motion->StartPos(&masterMove);
    if (result != 0) {
        return result;
    }
    result = coreMotion.motion->Wait(masterMove.axis);
    if (result != 0) {
        return result;
    }

    AdvSync::ECAMMasterData ecamMaster{};
    AdvSync::ECAMSlaveData ecamSlave{};
    ecamSlave.axisSelection.axisCount = 1;
    ecamMaster.axis = 2;
    ecamSlave.axisSelection.axis[0] = 1;
    ecamMaster.numPoints = pointCount;
    ecamSlave.numPoints = pointCount;
    ecamSlave.option.type = AdvSync::ECAMType::Normal;
    ecamMaster.option.source.type = AdvSync::ECAMSourceType::MasterCommandPos;
    ecamSlave.option.clutch.type = AdvSync::ECAMClutchType::None;
    ecamSlave.option.clutch.simpleCatchUpVelocity = 1000.0;
    ecamSlave.option.clutch.simpleCatchUpAcc = 10000.0;
    for (unsigned int index = 0; index < pointCount; ++index) {
        ecamMaster.pos[index] = masterPositions[index];
        ecamSlave.pos[index] = slavePositions[index];
    }

    result = ConfigureAndStartTaskEcam37(*advancedMotion.advSync, ecamChannel, ecamMaster, ecamSlave);
    if (result != 0) {
        return result;
    }

    masterMove.target = 300.0;
    result = coreMotion.motion->StartPos(&masterMove);
    if (result == 0) {
        result = coreMotion.motion->Wait(masterMove.axis);
    }

    const int stopResult = StopAndClearTaskEcam37(*advancedMotion.advSync, ecamChannel);
    if (stopResult == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(20));
    }
    return result != 0 ? result : stopResult;
}
