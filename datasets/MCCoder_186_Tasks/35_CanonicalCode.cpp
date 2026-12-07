#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask35(CoreMotion& coreMotion) {
    Motion::PosCommand sourceCommand{};
    sourceCommand.axis = 1;
    sourceCommand.target = -110.0;
    sourceCommand.profile.type = ProfileType::Trapezoidal;
    sourceCommand.profile.velocity = 1000.0;
    sourceCommand.profile.acc = 10000.0;
    sourceCommand.profile.dec = 10000.0;

    int result = coreMotion.motion->StartPos(&sourceCommand);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand triggeredCommand{};

    Trigger triggeredCommandTrigger{};
    triggeredCommand.axis = 5;
    triggeredCommand.target = -100.0;
    triggeredCommand.profile.type = ProfileType::Trapezoidal;
    triggeredCommand.profile.velocity = 1000.0;
    triggeredCommand.profile.acc = 10000.0;
    triggeredCommand.profile.dec = 10000.0;
    triggeredCommandTrigger.triggerAxis = 1;
    triggeredCommandTrigger.triggerType = TriggerType::RemainingDistance;
    triggeredCommandTrigger.triggerValue = 30.0;
    triggeredCommand.SetTrigger(triggeredCommandTrigger);

    result = coreMotion.motion->StartPos(&triggeredCommand);
    if (result != 0) {
        return result;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 1;
    axes.axis[1] = 5;
    return coreMotion.motion->Wait(&axes);
}
