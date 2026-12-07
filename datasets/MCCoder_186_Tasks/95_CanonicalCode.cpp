#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Use an ending velocity of 0 axis units per second.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask95(CoreMotion& coreMotion) {
    constexpr int axis = 8;

    Motion::PosCommand move{};
    move.axis = axis;
    move.target = 150.0;
    move.profile.type = ProfileType::Trapezoidal;
    move.profile.velocity = 1000.0;
    move.profile.acc = 10000.0;
    move.profile.dec = 10000.0;
    move.profile.startingVelocity = 0.0;
    move.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&move);
    if (result != 0) {
        return result;
    }
    result = coreMotion.motion->Wait(axis);
    if (result != 0) {
        return result;
    }

    Config::MotionParam parameters{};
    result = coreMotion.config->GetMotionParam(axis, &parameters);
    if (result != 0) {
        return result;
    }

    parameters.enableGlobalStartingVelocity = true;
    parameters.globalStartingVelocity = 555.0;
    Config::MotionParam parameterErrors{};
    result = coreMotion.config->SetMotionParam(
        axis, &parameters, &parameterErrors);
    if (result != 0) {
        return result;
    }

    move.target = 300.0;
    result = coreMotion.motion->StartPos(&move);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
