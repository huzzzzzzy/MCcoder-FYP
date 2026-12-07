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
// velocity 1000 axis units per second for the simultaneous Axis 3 and Axis 2
// source moves.

// Arms the event before starting Axes 3 and 2 together. Axis 1 starts when
// Axis 3 has completed 300 ms of its position profile. The event is removed
// on every path after successful creation. Returns 0 on success, otherwise a
// native WMX3 error code.

int RunCanonicalTask135(EventControl& eventControl, CoreMotion& coreMotion) {
    CoreMotionEventInput input{};
    input.inputFunction =
        CoreMotionEventInput::CoreMotionEventInputType::CompletedTime;
    input.input.completedTime.axis = 3;
    input.input.completedTime.invert = 0U;
    input.input.completedTime.timeMilliseconds = 300.0;
    input.input.completedTime.disableIdleAxisTrigger = 1U;

    CoreMotionEventOutput output{};
    output.outputFunction =
        CoreMotionEventOutput::CoreMotionEventOutputType::StartSinglePos;
    output.output.startSinglePos.axis = 1;
    output.output.startSinglePos.target = 300.0;
    output.output.startSinglePos.type = ProfileType::Trapezoidal;
    output.output.startSinglePos.velocity = 1000.0;
    output.output.startSinglePos.acc = 10000.0;
    output.output.startSinglePos.dec = 10000.0;
    output.output.startSinglePos.startingVelocity = 0.0;
    output.output.startSinglePos.endVelocity = 0.0;

    int eventId = -1;
    int result = eventControl.SetEvent(&eventId, &input, &output);
    if (result != 0) {
        return result;
    }

    result = eventControl.EnableEvent(eventId, 1U);
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));

        Motion::PosCommand sourceMotions[2]{};
        sourceMotions[0].axis = 3;
        sourceMotions[0].target = 2000.0;
        sourceMotions[0].profile.type = ProfileType::Trapezoidal;
        sourceMotions[0].profile.velocity = 1000.0;
        sourceMotions[0].profile.acc = 10000.0;
        sourceMotions[0].profile.dec = 10000.0;
        sourceMotions[0].profile.startingVelocity = 0.0;
        sourceMotions[0].profile.endVelocity = 0.0;
        sourceMotions[1] = sourceMotions[0];
        sourceMotions[1].axis = 2;

        result = coreMotion.motion->StartPos(2U, sourceMotions);
    }

    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 3;
        axes.axis[0] = 3;
        axes.axis[1] = 2;
        axes.axis[2] = 1;
        result = coreMotion.motion->Wait(&axes);
    }

    const int removeResult = eventControl.RemoveEvent(eventId);
    return result != 0 ? result : removeResult;
}
