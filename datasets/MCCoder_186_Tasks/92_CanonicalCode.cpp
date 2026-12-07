#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Use a velocity of 1000 axis units per second. Start the motion from rest
// and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask92(CoreMotion& coreMotion) {
    constexpr int axis = 10;
    constexpr double requestedWidth = 0.234;

    Config::FeedbackParam parameters{};
    int result = coreMotion.config->GetFeedbackParam(axis, &parameters);
    if (result != 0) {
        return result;
    }

    parameters.inPosWidth = requestedWidth;
    Config::FeedbackParam parameterErrors{};
    result = coreMotion.config->SetFeedbackParam(
        axis, &parameters, &parameterErrors);
    if (result != 0) {
        return result;
    }

    Config::FeedbackParam verifiedParameters{};
    result = coreMotion.config->GetFeedbackParam(axis, &verifiedParameters);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand move{};
    move.axis = axis;
    move.target = verifiedParameters.inPosWidth == requestedWidth
        ? 234.0
        : -234.0;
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
