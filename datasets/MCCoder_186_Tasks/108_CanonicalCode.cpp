#include "CoreMotionApi.h"
#include "IOApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity. Use the
// preceding absolute interpolation velocity of 1200 for the relative
// interpolation as well.

// Output 0.7 is reset after every successful set-high. Returns 0 on success,
// otherwise a native WMX3 error code.

int RunCanonicalTask108(IO& io, CoreMotion& coreMotion) {
    constexpr double defaultAcceleration = 10000.0;

    Motion::PosCommand move{};
    move.axis = 7;
    move.target = 220.0;
    move.profile.type = ProfileType::Trapezoidal;
    move.profile.velocity = 1500.0;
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

    result = io.SetOutBit(0, 7, 1);
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(200));
    }
    const int resetOutputResult = io.SetOutBit(0, 7, 0);
    if (result != 0) {
        return result;
    }
    if (resetOutputResult != 0) {
        return resetOutputResult;
    }

    Motion::LinearIntplCommand linear{};
    linear.axisCount = 2;
    linear.axis[0] = 7;
    linear.axis[1] = 9;
    linear.target[0] = 200.0;
    linear.target[1] = 50.0;
    linear.profile.type = ProfileType::Trapezoidal;
    linear.profile.velocity = 1200.0;
    linear.profile.acc = defaultAcceleration;
    linear.profile.dec = defaultAcceleration;
    linear.profile.startingVelocity = 0.0;
    linear.profile.endVelocity = 0.0;

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 7;
    axes.axis[1] = 9;

    result = coreMotion.motion->StartLinearIntplPos(&linear);
    if (result == 0) {
        result = coreMotion.motion->Wait(&axes);
    }
    if (result != 0) {
        return result;
    }

    linear.target[0] = -100.0;
    linear.target[1] = 50.0;
    result = coreMotion.motion->StartLinearIntplMov(&linear);
    if (result == 0) {
        result = coreMotion.motion->Wait(&axes);
    }
    if (result != 0) {
        return result;
    }

    Motion::CenterAndLengthCircularIntplCommand circular{};
    circular.axis[0] = 7;
    circular.axis[1] = 9;
    circular.centerPos[0] = 50.0;
    circular.centerPos[1] = 50.0;
    circular.clockwise = 0;
    circular.arcLengthDegree = 270.0;
    circular.profile.type = ProfileType::Trapezoidal;
    circular.profile.velocity = 1000.0;
    circular.profile.acc = defaultAcceleration;
    circular.profile.dec = defaultAcceleration;
    circular.profile.startingVelocity = 0.0;
    circular.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartCircularIntplPos(&circular);
    if (result == 0) {
        result = coreMotion.motion->Wait(&axes);
    }
    return result;
}
