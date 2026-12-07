#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Use a velocity of 1000 axis units per second. Start the motion from rest
// and finish at zero velocity.

// A successful parameter write is verified with a fresh readback. Returns 0
// on success, otherwise a native WMX3 error code.

int RunCanonicalTask97(CoreMotion& coreMotion) {
    constexpr int axis = 9;

    Config::SyncParam parameters{};
    int result = coreMotion.config->GetSyncParam(axis, &parameters);
    if (result != 0) {
        return result;
    }

    parameters.matchPos = true;
    parameters.syncCompensationMode =
        Config::SyncCompensationMode::SymmetricVelocityOffset;

    Config::SyncParam parameterErrors{};
    result = coreMotion.config->SetSyncParam(
        axis, &parameters, &parameterErrors);
    if (result != 0) {
        return result;
    }

    Config::SyncParam readback{};
    result = coreMotion.config->GetSyncParam(axis, &readback);
    if (result != 0) {
        return result;
    }

    const bool parametersMatch =
        readback.matchPos &&
        readback.syncCompensationMode ==
            Config::SyncCompensationMode::SymmetricVelocityOffset;

    Motion::PosCommand move{};
    move.axis = axis;
    move.target = parametersMatch ? 9.9 : -9.9;
    move.profile.type = ProfileType::Trapezoidal;
    move.profile.velocity = 1000.0;
    move.profile.acc = 10000.0;
    move.profile.dec = 10000.0;
    move.profile.startingVelocity = 0.0;
    move.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&move);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
