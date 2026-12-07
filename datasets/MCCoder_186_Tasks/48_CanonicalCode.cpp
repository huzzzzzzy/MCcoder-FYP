#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask48(CoreMotion& coreMotion) {
    constexpr int axis = 8;

    Motion::PosCommand firstMove{};
    firstMove.axis = axis;
    firstMove.target = 30.0;
    firstMove.profile.type = ProfileType::Trapezoidal;
    firstMove.profile.velocity = 1000.0;
    firstMove.profile.acc = 10000.0;
    firstMove.profile.dec = 10000.0;
    firstMove.profile.startingVelocity = 0.0;
    firstMove.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartMov(&firstMove);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand triggeredMove{};

    Trigger triggeredMoveTrigger{};
    triggeredMove.axis = axis;
    triggeredMove.profile = firstMove.profile;
    triggeredMoveTrigger.triggerAxis = axis;
    triggeredMoveTrigger.triggerType = TriggerType::RemainingTime;
    triggeredMoveTrigger.triggerValue = 10.0;
    triggeredMove.SetTrigger(triggeredMoveTrigger);

    Motion::WaitCondition overrideReady{};
    overrideReady.waitConditionType =
        Motion::WaitConditionType::MotionStartedOverrideReady;
    overrideReady.axisCount = 1;
    overrideReady.axis[0] = axis;

    constexpr double triggeredDistances[] = {-30.0, 60.0, -60.0};
    for (unsigned int index = 0; index < 3; ++index) {
        triggeredMove.target = triggeredDistances[index];
        result = coreMotion.motion->StartMov(&triggeredMove);
        if (result != 0) {
            return result;
        }

        if (index + 1 < 3) {
            result = coreMotion.motion->Wait(&overrideReady);
            if (result != 0) {
                return result;
            }
        }
    }

    return coreMotion.motion->Wait(axis);
}
