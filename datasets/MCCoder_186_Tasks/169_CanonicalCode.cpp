#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal profile with velocity 1000,
// equal acceleration and deceleration of 10000, and zero boundary velocities
// for both Axis 5 moves. For the Axis 8 Time-Acceleration Jerk-Ratio move,
// use equal acceleration and deceleration times of 50 milliseconds, equal
// jerk ratios of 0.5, and zero boundary velocities.

// The conditional move is issued only when Axis 5 Pos Cmd equals 200. Returns
// 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask169(CoreMotion& coreMotion) {
    constexpr int conditionalAxis = 5;

    Motion::PosCommand conditionalMove{};
    conditionalMove.axis = conditionalAxis;
    conditionalMove.target = 200.0;
    conditionalMove.profile.type = ProfileType::Trapezoidal;
    conditionalMove.profile.velocity = 1000.0;
    conditionalMove.profile.acc = 10000.0;
    conditionalMove.profile.dec = 10000.0;
    conditionalMove.profile.startingVelocity = 0.0;
    conditionalMove.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&conditionalMove);
    if (result == 0) {
        result = coreMotion.motion->Wait(conditionalAxis);
    }
    if (result != 0) {
        return result;
    }

    CoreMotionStatus status{};
    result = coreMotion.GetStatus(&status);
    if (result != 0) {
        return result;
    }

    if (status.axesStatus[conditionalAxis].posCmd == 200.0) {
        conditionalMove.target = 50.0;
        result = coreMotion.motion->StartPos(&conditionalMove);
        if (result == 0) {
            result = coreMotion.motion->Wait(conditionalAxis);
        }
        if (result != 0) {
            return result;
        }
    }

    Motion::PosCommand finalMove{};
    finalMove.axis = 8;
    finalMove.target = 99.0;
    finalMove.profile.type = ProfileType::TimeAccJerkRatio;
    finalMove.profile.velocity = 1000.0;
    finalMove.profile.accTimeMilliseconds = 50.0;
    finalMove.profile.decTimeMilliseconds = 50.0;
    finalMove.profile.jerkAccRatio = 0.5;
    finalMove.profile.jerkDecRatio = 0.5;
    finalMove.profile.startingVelocity = 0.0;
    finalMove.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&finalMove);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(finalMove.axis);
}
