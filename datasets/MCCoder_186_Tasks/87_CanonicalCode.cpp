#include "CompensationApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// Pitch compensation is disabled on every exit path after it has been
// enabled. Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask87(Compensation& compensation,
                       CoreMotion& coreMotion) {
    constexpr int axis = 4;
    constexpr int pointCount = 11;
    constexpr double defaultAcceleration = 10000.0;
    const double compensationValues[pointCount] = {
        2.0, 4.0, 6.0, 8.0, 10.0, 12.0,
        14.0, 16.0, 18.0, 20.0, -10.0,
    };

    PitchErrorCompensationData pitchError{};
    pitchError.enable = 1;
    pitchError.pitchInterval = 10.0;
    pitchError.pitchCount = pointCount;
    pitchError.pitchOriginIndex = 0;
    pitchError.pitchOriginPosition = 0.0;
    for (int point = 0; point < pointCount; ++point) {
        pitchError.pitchCompensationValue[point] =
            compensationValues[point];
    }

    int result = compensation.SetPitchErrorCompensation(axis, &pitchError);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand move{};
    move.axis = axis;
    move.target = 110.0;
    move.profile.type = ProfileType::Trapezoidal;
    move.profile.velocity = 2000.0;
    move.profile.acc = defaultAcceleration;
    move.profile.dec = defaultAcceleration;
    move.profile.startingVelocity = 0.0;
    move.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&move);
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }

    const int disableResult =
        compensation.DisablePitchErrorCompensation(axis);
    return result != 0 ? result : disableResult;
}
