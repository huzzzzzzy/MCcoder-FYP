#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Use a velocity of 1000 axis units per second. Start the motion from rest
// and finish at zero velocity.

// Trigger Flight Recorder On Amp Alarm is a system-wide scalar in the native
// WMX3 FlightRecorderParam, although the task associates the check with Axis
// 8. Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask98(CoreMotion& coreMotion) {
    constexpr int axis = 8;

    Config::FlightRecorderParam parameters{};
    int result = coreMotion.config->GetFlightRecorderParam(&parameters);
    if (result != 0) {
        return result;
    }

    parameters.triggerFlightRecorderOnAmpAlarm = false;

    Config::FlightRecorderParam parameterErrors{};
    result = coreMotion.config->SetFlightRecorderParam(
        &parameters, &parameterErrors);
    if (result != 0) {
        return result;
    }

    Config::FlightRecorderParam readback{};
    result = coreMotion.config->GetFlightRecorderParam(&readback);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand move{};
    move.axis = axis;
    move.target = !readback.triggerFlightRecorderOnAmpAlarm ? 88.0 : -88.0;
    move.profile.type = ProfileType::Trapezoidal;
    move.profile.velocity = 1000.0;
    move.profile.acc = 10000.0;
    move.profile.dec = 10000.0;
    move.profile.startingVelocity = 0.0;
    move.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&move);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
