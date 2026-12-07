#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use equal acceleration and deceleration of
// 10000 axis units per second squared. Use the same jerk ratio for
// acceleration and deceleration, with a ratio of 0.3 on both sides. Start the
// motion from rest and finish at zero velocity.

// The specified 0.3 acceleration jerk ratio is also used for deceleration for
// a symmetric JerkRatio profile. Returns 0 on success, otherwise a native
// WMX3 error code.

int RunCanonicalTask7(CoreMotion& coreMotion) {
    constexpr int axis = 6;
    constexpr double defaultAcceleration = 10000.0;
    constexpr double jerkRatio = 0.3;

    Motion::PosCommand posCommand{};
    posCommand.axis = axis;
    posCommand.target = 199.9;
    posCommand.profile.type = ProfileType::JerkRatio;
    posCommand.profile.velocity = 2000.0;
    posCommand.profile.acc = defaultAcceleration;
    posCommand.profile.dec = defaultAcceleration;
    posCommand.profile.jerkAccRatio = jerkRatio;
    posCommand.profile.jerkDecRatio = jerkRatio;
    posCommand.profile.startingVelocity = 0.0;
    posCommand.profile.endVelocity = 0.0;

    const int startResult = coreMotion.motion->StartMov(&posCommand);
    if (startResult != 0) {
        return startResult;
    }

    return coreMotion.motion->Wait(axis);
}
