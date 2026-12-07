#include "CoreMotionApi.h"
#include "EventApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity. Use
// velocity 1000 axis units per second for the event-triggered Axis 12 move.

// The EqualPos event is armed before Axis 10 starts. No Wait is inserted
// between the initial Axis 10 command and its RemainingDistance-triggered
// command. Axis 10 crosses position 100 on the triggered move toward 300,
// which starts Axis 12. The event is removed on every post-creation path.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask153(EventControl& eventControl, CoreMotion& coreMotion) {
    CoreMotionEventInput eventInput{};
    eventInput.inputFunction =
        CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventInput.input.equalPos.axis = 10;
    eventInput.input.equalPos.pos = 100.0;

    CoreMotionEventOutput eventOutput{};
    eventOutput.outputFunction =
        CoreMotionEventOutput::CoreMotionEventOutputType::StartSinglePos;
    eventOutput.output.startSinglePos.axis = 12;
    eventOutput.output.startSinglePos.target = -50.0;
    eventOutput.output.startSinglePos.type = ProfileType::Trapezoidal;
    eventOutput.output.startSinglePos.velocity = 1000.0;
    eventOutput.output.startSinglePos.acc = 10000.0;
    eventOutput.output.startSinglePos.dec = 10000.0;
    eventOutput.output.startSinglePos.startingVelocity = 0.0;
    eventOutput.output.startSinglePos.endVelocity = 0.0;

    int eventId = -1;
    int result =
        eventControl.SetEvent(&eventId, &eventInput, &eventOutput);
    if (result != 0) {
        return result;
    }

    result = eventControl.EnableEvent(eventId, 1U);
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }

    Motion::PosCommand initialMove{};
    initialMove.axis = 10;
    initialMove.target = -800.0;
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
    triggeredMoveTrigger.triggerType = TriggerType::RemainingDistance;
    triggeredMoveTrigger.triggerValue = 400.0;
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
