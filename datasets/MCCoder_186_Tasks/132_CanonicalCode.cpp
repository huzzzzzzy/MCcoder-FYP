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
// velocity 1000 axis units per second for the Axis 2 source move.

// Arms the event before starting Axis 2 so the 1000 ms RemainingTime
// transition cannot be missed by the Windows application. The event is
// removed on every path after successful creation. Returns 0 on success,
// otherwise a native WMX3 error code.

int RunCanonicalTask132(EventControl& eventControl, CoreMotion& coreMotion) {
    CoreMotionEventInput input{};
    input.inputFunction =
        CoreMotionEventInput::CoreMotionEventInputType::RemainingTime;
    input.input.remainingTime.axis = 2;
    input.input.remainingTime.invert = 0U;
    input.input.remainingTime.timeMilliseconds = 1000.0;
    input.input.remainingTime.disableIdleAxisTrigger = 1U;

    CoreMotionEventOutput output{};
    output.outputFunction =
        CoreMotionEventOutput::CoreMotionEventOutputType::StartSinglePos;
    output.output.startSinglePos.axis = 1;
    output.output.startSinglePos.target = 500.0;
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

        Motion::PosCommand sourceMotion{};
        sourceMotion.axis = 2;
        sourceMotion.target = 2000.0;
        sourceMotion.profile.type = ProfileType::Trapezoidal;
        sourceMotion.profile.velocity = 1000.0;
        sourceMotion.profile.acc = 10000.0;
        sourceMotion.profile.dec = 10000.0;
        sourceMotion.profile.startingVelocity = 0.0;
        sourceMotion.profile.endVelocity = 0.0;
        result = coreMotion.motion->StartPos(&sourceMotion);
    }

    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 2;
        axes.axis[1] = 1;
        result = coreMotion.motion->Wait(&axes);
    }

    const int removeResult = eventControl.RemoveEvent(eventId);
    return result != 0 ? result : removeResult;
}
