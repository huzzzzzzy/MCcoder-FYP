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

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity. Use the master-axis
// command position as the E-CAM source and do not use a clutch. Reuse the
// stated velocity of 2000 axis units per second for the final move to 800.

// The final move reuses the requested 2000-unit velocity. E-CAM is stopped on
// every post-start path. Returns 0 on success, otherwise a native WMX3 error
// code.

int RunCanonicalTask76(AdvancedMotion& advancedMotion,
                       CoreMotion& coreMotion) {
    constexpr int ecamChannel = 0;
    constexpr int masterAxis = 5;
    constexpr unsigned int pointCount = 5;
    constexpr double masterPositions[pointCount] = {
        -100.0, -50.0, 0.0, 50.0, 100.0,
    };
    constexpr double slavePositions[pointCount] = {
        100.0, 150.0, 100.0, 50.0, 100.0,
    };

    Motion::PosCommand masterMove{};
    masterMove.axis = masterAxis;
    masterMove.target = -400.0;
    masterMove.profile.type = ProfileType::Trapezoidal;
    masterMove.profile.velocity = 2000.0;
    masterMove.profile.acc = 10000.0;
    masterMove.profile.dec = 10000.0;
    masterMove.profile.startingVelocity = 0.0;
    masterMove.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&masterMove);
    if (result == 0) {
        result = coreMotion.motion->Wait(masterAxis);
    }
    if (result != 0) {
        return result;
    }

    AdvSync::ECAMMasterData ecamMaster{};
    AdvSync::ECAMSlaveData ecamSlave{};
    ecamSlave.axisSelection.axisCount = 1;
    ecamMaster.axis = masterAxis;
    ecamSlave.axisSelection.axis[0] = 4;
    ecamMaster.numPoints = pointCount;
    ecamSlave.numPoints = pointCount;
    ecamSlave.option.type = AdvSync::ECAMType::Periodic;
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
        return result;
    }

    masterMove.target = 800.0;
    result = coreMotion.motion->StartPos(&masterMove);
    if (result == 0) {
        result = coreMotion.motion->Wait(masterAxis);
    }

    const int stopResult = StopAndClearTaskEcam37(*advancedMotion.advSync, ecamChannel);
    if (stopResult == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(20));
    }
    return result != 0 ? result : stopResult;
}
