#include "CoreMotionApi.h"
#include "EventApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Arms an event that starts Axis 1 when Axis 3 is at most 500 units from its
// target, then starts the Axis 3 source move. Idle-axis triggering is disabled
// so the condition cannot fire before the source motion begins. The event is
// removed on every path after successful creation.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask140(EventControl& eventControl, CoreMotion& coreMotion) {
    CoreMotionEventInput input{};
    input.inputFunction =
        CoreMotionEventInput::CoreMotionEventInputType::DistanceToTarget;
    input.input.distanceToTarget.axis = 3;
    input.input.distanceToTarget.invert = 0U;
    input.input.distanceToTarget.distance = 500.0;
    input.input.distanceToTarget.disableIdleAxisTrigger = 1U;

    CoreMotionEventOutput output{};
    output.outputFunction =
        CoreMotionEventOutput::CoreMotionEventOutputType::StartSinglePos;
    output.output.startSinglePos.axis = 1;
    output.output.startSinglePos.target = -200.0;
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

    result = eventControl.EnableEvent(eventId, 1);
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));

        Motion::PosCommand sourceMove{};
        sourceMove.axis = 3;
        sourceMove.target = 1200.0;
        sourceMove.profile.type = ProfileType::Trapezoidal;
        sourceMove.profile.velocity = 1000.0;
        sourceMove.profile.acc = 10000.0;
        sourceMove.profile.dec = 10000.0;
        sourceMove.profile.startingVelocity = 0.0;
        sourceMove.profile.endVelocity = 0.0;
        result = coreMotion.motion->StartPos(&sourceMove);
    }

    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 1;
        axes.axis[1] = 3;
        result = coreMotion.motion->Wait(&axes);
    }

    const int removeResult = eventControl.RemoveEvent(eventId);
    return result != 0 ? result : removeResult;
}
