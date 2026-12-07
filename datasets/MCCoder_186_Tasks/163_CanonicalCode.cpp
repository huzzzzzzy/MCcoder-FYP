#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// Every completed motion is checked before the following status read or
// interpolation begins. Returns 0 on success, otherwise a native WMX3 error
// code.

int RunCanonicalTask163(CoreMotion& coreMotion) {
    constexpr int axis = 3;

    Motion::JogCommand jog{};
    jog.axis = axis;
    jog.profile.type = ProfileType::Trapezoidal;
    jog.profile.velocity = 90.0;
    jog.profile.acc = 10000.0;
    jog.profile.dec = 10000.0;
    jog.profile.startingVelocity = 0.0;
    jog.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartJog(&jog);
    if (result != 0) {
        return result;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(500));

    result = coreMotion.motion->Stop(axis);
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }
    if (result != 0) {
        return result;
    }

    CoreMotionStatus status{};
    result = coreMotion.GetStatus(&status);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand conditionalMove{};
    conditionalMove.axis = axis;
    conditionalMove.target =
        status.axesStatus[axis].actualPos > 20.0 ? 150.0 : -150.0;
    conditionalMove.profile.type = ProfileType::Trapezoidal;
    conditionalMove.profile.velocity = 1000.0;
    conditionalMove.profile.acc = 10000.0;
    conditionalMove.profile.dec = 10000.0;
    conditionalMove.profile.startingVelocity = 0.0;
    conditionalMove.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&conditionalMove);
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }
    if (result != 0) {
        return result;
    }

    Motion::LinearIntplCommand interpolation{};
    interpolation.axisCount = 2;
    interpolation.axis[0] = 1;
    interpolation.axis[1] = 3;
    interpolation.target[0] = 100.0;
    interpolation.target[1] = 0.0;
    interpolation.profile.type = ProfileType::Trapezoidal;
    interpolation.profile.velocity = 1000.0;
    interpolation.profile.acc = 10000.0;
    interpolation.profile.dec = 10000.0;
    interpolation.profile.startingVelocity = 0.0;
    interpolation.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartLinearIntplPos(&interpolation);
    if (result != 0) {
        return result;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 1;
    axes.axis[1] = 3;
    return coreMotion.motion->Wait(&axes);
}
