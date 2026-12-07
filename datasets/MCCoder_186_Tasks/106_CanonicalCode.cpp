#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask106(CoreMotion& coreMotion) {
    constexpr double defaultAcceleration = 10000.0;

    Motion::PosCommand move{};
    move.axis = 6;
    move.target = 220.0;
    move.profile.type = ProfileType::Trapezoidal;
    move.profile.velocity = 1600.0;
    move.profile.acc = defaultAcceleration;
    move.profile.dec = defaultAcceleration;
    move.profile.startingVelocity = 0.0;
    move.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&move);
    if (result == 0) {
        result = coreMotion.motion->Wait(move.axis);
    }
    if (result != 0) {
        return result;
    }

    move.target = 110.0;
    move.profile.velocity = 600.0;
    result = coreMotion.motion->StartMov(&move);
    if (result == 0) {
        result = coreMotion.motion->Wait(move.axis);
    }
    if (result != 0) {
        return result;
    }

    Motion::LinearIntplCommand linear{};
    linear.axisCount = 2;
    linear.axis[0] = 6;
    linear.axis[1] = 8;
    linear.target[0] = 200.0;
    linear.target[1] = 50.0;
    linear.profile.type = ProfileType::Trapezoidal;
    linear.profile.velocity = 1100.0;
    linear.profile.acc = defaultAcceleration;
    linear.profile.dec = defaultAcceleration;
    linear.profile.startingVelocity = 0.0;
    linear.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartLinearIntplPos(&linear);
    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 6;
        axes.axis[1] = 8;
        result = coreMotion.motion->Wait(&axes);
    }
    return result;
}
