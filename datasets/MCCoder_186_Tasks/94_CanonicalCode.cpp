#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Use a velocity of 1000 axis units per second. Start the motion from rest
// and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask94(CoreMotion& coreMotion) {
    constexpr int axis = 2;
    constexpr double requestedPositiveLimit = 133.0;
    constexpr double requestedNegativeLimit = -133.0;

    Config::LimitParam parameters{};
    int result = coreMotion.config->GetLimitParam(axis, &parameters);
    if (result != 0) {
        return result;
    }

    parameters.softLimitPositivePos = requestedPositiveLimit;
    parameters.softLimitNegativePos = requestedNegativeLimit;
    Config::LimitParam parameterErrors{};
    result = coreMotion.config->SetLimitParam(
        axis, &parameters, &parameterErrors);
    if (result != 0) {
        return result;
    }

    Config::LimitParam verifiedParameters{};
    result = coreMotion.config->GetLimitParam(axis, &verifiedParameters);
    if (result != 0) {
        return result;
    }

    const bool parametersMatch =
        verifiedParameters.softLimitPositivePos == requestedPositiveLimit &&
        verifiedParameters.softLimitNegativePos == requestedNegativeLimit;

    Motion::PosCommand move{};
    move.axis = axis;
    move.target = parametersMatch ? 132.0 : -132.0;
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
