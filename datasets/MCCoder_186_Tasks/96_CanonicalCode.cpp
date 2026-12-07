#include "CoreMotionApi.h"

#include <cmath>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Use a velocity of 1000 axis units per second. Start the motion
// from rest and finish at zero velocity.

// A successful parameter write is verified with a fresh readback. Returns 0
// on success, otherwise a native WMX3 error code.

int RunCanonicalTask96(CoreMotion& coreMotion) {
    constexpr int axis = 6;
    constexpr double followingErrorStopped = 0.02;
    constexpr double followingErrorMoving = 0.05;
    constexpr double comparisonTolerance = 1.0e-12;

    Config::AlarmParam parameters{};
    int result = coreMotion.config->GetAlarmParam(axis, &parameters);
    if (result != 0) {
        return result;
    }

    parameters.followingErrorStopped = followingErrorStopped;
    parameters.followingErrorMoving = followingErrorMoving;
    parameters.servoOffDuringAmpAlarm = false;

    Config::AlarmParam parameterErrors{};
    result = coreMotion.config->SetAlarmParam(
        axis, &parameters, &parameterErrors);
    if (result != 0) {
        return result;
    }

    Config::AlarmParam readback{};
    result = coreMotion.config->GetAlarmParam(axis, &readback);
    if (result != 0) {
        return result;
    }

    const bool parametersMatch =
        std::abs(readback.followingErrorStopped - followingErrorStopped) <=
            comparisonTolerance &&
        std::abs(readback.followingErrorMoving - followingErrorMoving) <=
            comparisonTolerance &&
        !readback.servoOffDuringAmpAlarm;

    Motion::PosCommand move{};
    move.axis = axis;
    move.target = parametersMatch ? 99.0 : 66.0;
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
