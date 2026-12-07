#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask41(CoreMotion& coreMotion) {
    constexpr int axis = 1;

    Motion::PosCommand firstMove{};
    firstMove.axis = axis;
    firstMove.target = 66.6;
    firstMove.profile.type = ProfileType::Trapezoidal;
    firstMove.profile.velocity = 600.0;
    firstMove.profile.acc = 10000.0;
    firstMove.profile.dec = 10000.0;
    firstMove.profile.startingVelocity = 0.0;
    firstMove.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&firstMove);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand triggeredMove{};

    Trigger triggeredMoveTrigger{};
    triggeredMove.axis = axis;
    triggeredMove.target = -66.6;
    triggeredMove.profile.type = ProfileType::Trapezoidal;
    triggeredMove.profile.velocity = 1000.0;
    triggeredMove.profile.acc = 10000.0;
    triggeredMove.profile.dec = 10000.0;
    triggeredMove.profile.startingVelocity = 0.0;
    triggeredMove.profile.endVelocity = 0.0;
    triggeredMoveTrigger.triggerAxis = axis;
    triggeredMoveTrigger.triggerType = TriggerType::RemainingDistance;
    triggeredMoveTrigger.triggerValue = 6.6;
    triggeredMove.SetTrigger(triggeredMoveTrigger);

    result = coreMotion.motion->StartPos(&triggeredMove);
    if (result != 0) {
        return result;
    }

    return coreMotion.motion->Wait(axis);
}
