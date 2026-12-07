#include "CoreMotionApi.h"
#include "EventApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The source move normally starts below 400 and travels in the positive
// direction. GreaterPos implements the requested crossing without relying on
// an exact cyclic sample at 400. The event is armed before motion, receives an
// automatic ID, and is removed on every post-creation path. The absolute
// triggered override is registered without an intervening Wait.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask175(EventControl& eventControl, CoreMotion& coreMotion) {
    CoreMotionEventInput eventInput{};
    eventInput.inputFunction =
        CoreMotionEventInput::CoreMotionEventInputType::GreaterPos;
    eventInput.input.greaterPos.axis = 10;
    eventInput.input.greaterPos.pos = 400.0;

    CoreMotionEventOutput eventOutput{};
    eventOutput.outputFunction =
        CoreMotionEventOutput::CoreMotionEventOutputType::StartSinglePos;
    eventOutput.output.startSinglePos.axis = 12;
    eventOutput.output.startSinglePos.type = ProfileType::Trapezoidal;
    eventOutput.output.startSinglePos.target = 80.0;
    eventOutput.output.startSinglePos.velocity = 1000.0;
    eventOutput.output.startSinglePos.acc = 10000.0;
    eventOutput.output.startSinglePos.dec = 10000.0;
    eventOutput.output.startSinglePos.startingVelocity = 0.0;
    eventOutput.output.startSinglePos.endVelocity = 0.0;

    int eventId = -1;
    int result = eventControl.SetEvent(&eventId, &eventInput, &eventOutput);
    if (result != 0) {
        return result;
    }

    result = eventControl.EnableEvent(eventId, 1);
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }

    Motion::PosCommand initialMove{};
    initialMove.axis = 10;
    initialMove.target = 800.0;
    initialMove.profile.type = ProfileType::Trapezoidal;
    initialMove.profile.velocity = 600.0;
    initialMove.profile.acc = 10000.0;
    initialMove.profile.dec = 10000.0;
    initialMove.profile.startingVelocity = 0.0;
    initialMove.profile.endVelocity = 0.0;

    if (result == 0) {
        result = coreMotion.motion->StartPos(&initialMove);
    }

    Motion::PosCommand triggeredMove{};

    Trigger triggeredMoveTrigger{};
    triggeredMove.axis = 10;
    triggeredMove.target = 300.0;
    triggeredMove.profile.type = ProfileType::Trapezoidal;
    triggeredMove.profile.velocity = 1000.0;
    triggeredMove.profile.acc = 10000.0;
    triggeredMove.profile.dec = 10000.0;
    triggeredMove.profile.startingVelocity = 0.0;
    triggeredMove.profile.endVelocity = 0.0;
    triggeredMoveTrigger.triggerAxis = 10;
    triggeredMoveTrigger.triggerType = TriggerType::DistanceToTarget;
    triggeredMoveTrigger.triggerValue = 200.0;
    triggeredMove.SetTrigger(triggeredMoveTrigger);

    if (result == 0) {
        result = coreMotion.motion->StartPos(&triggeredMove);
    }

    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 10;
        axes.axis[1] = 12;
        result = coreMotion.motion->Wait(&axes);
    }

    const int removeResult = eventControl.RemoveEvent(eventId);
    return result != 0 ? result : removeResult;
}
