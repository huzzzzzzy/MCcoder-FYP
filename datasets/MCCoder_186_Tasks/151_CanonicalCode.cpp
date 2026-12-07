#include "CoreMotionApi.h"
#include "EventApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal profile with velocity 1000,
// equal acceleration and deceleration of 10000, and zero boundary velocities
// for the move to 2200. For the final Jerk-Limited Fixed-Velocity-T move, use
// equal acceleration and deceleration of 10000, equal jerk limits of 1000
// axis units per second cubed, and zero boundary velocities.

// The EqualPos event stops the initial Axis 0 move at position 1000. After
// that event is removed, Axis 0 moves to 2000 with the requested profile.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask151(EventControl& eventControl, CoreMotion& coreMotion) {
    constexpr int axis = 0;

    CoreMotionEventInput input{};
    input.inputFunction =
        CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    input.input.equalPos.axis = axis;
    input.input.equalPos.pos = 1000.0;

    CoreMotionEventOutput output{};
    output.outputFunction =
        CoreMotionEventOutput::CoreMotionEventOutputType::StopSingleAxis;
    output.output.stopSingleAxis.axis = axis;

    int eventId = -1;
    int result = eventControl.SetEvent(&eventId, &input, &output);
    if (result != 0) {
        return result;
    }

    result = eventControl.EnableEvent(eventId, 1U);
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));

        Motion::PosCommand initialMove{};
        initialMove.axis = axis;
        initialMove.target = 2200.0;
        initialMove.profile.type = ProfileType::Trapezoidal;
        initialMove.profile.velocity = 1000.0;
        initialMove.profile.acc = 10000.0;
        initialMove.profile.dec = 10000.0;
        initialMove.profile.startingVelocity = 0.0;
        initialMove.profile.endVelocity = 0.0;
        result = coreMotion.motion->StartPos(&initialMove);
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }

    const int removeResult = eventControl.RemoveEvent(eventId);
    if (result != 0) {
        return result;
    }
    if (removeResult != 0) {
        return removeResult;
    }

    Motion::PosCommand finalMove{};
    finalMove.axis = axis;
    finalMove.target = 2000.0;
    finalMove.profile.type = ProfileType::JerkLimitedFixedVelocityT;
    finalMove.profile.velocity = 1000.0;
    finalMove.profile.acc = 10000.0;
    finalMove.profile.dec = 10000.0;
    finalMove.profile.jerkAcc = 1000.0;
    finalMove.profile.jerkDec = 1000.0;
    finalMove.profile.startingVelocity = 0.0;
    finalMove.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&finalMove);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
