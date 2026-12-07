#include "CoreMotionApi.h"
#include "IOApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Apply 10000 axis units per second squared
// during both acceleration and deceleration. Start the motion from rest and
// finish at zero velocity. Use velocity 1000 axis units per second for every
// motion after the first Axis 6 move. Use Trapezoidal profiles throughout,
// and disengage the synchronous relationship after the final Axis 6 move.

// The synchronous relationship is temporary and is resolved on every path
// after it is established. Returns a native WMX3 error code on failure.

int RunCanonicalTask116(CoreMotion& coreMotion, IO& io) {
    constexpr double defaultVelocity = 1000.0;
    constexpr double defaultAcceleration = 10000.0;

    Motion::PosCommand position{};
    position.axis = 6;
    position.target = 20.0;
    position.profile.type = ProfileType::Trapezoidal;
    position.profile.velocity = 900.0;
    position.profile.acc = defaultAcceleration;
    position.profile.dec = defaultAcceleration;
    position.profile.startingVelocity = 0.0;
    position.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&position);
    if (result == 0) {
        result = coreMotion.motion->Wait(position.axis);
    }
    if (result != 0) {
        return result;
    }

    result = io.SetOutBit(6, 7, 1);
    if (result != 0) {
        return result;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    result = io.SetOutBit(6, 7, 0);
    if (result != 0) {
        return result;
    }

    position.axis = 7;
    position.target = 30.0;
    position.profile.velocity = defaultVelocity;
    result = coreMotion.motion->StartPos(&position);
    if (result == 0) {
        result = coreMotion.motion->Wait(position.axis);
    }
    if (result != 0) {
        return result;
    }

    Motion::LinearIntplCommand linear{};
    linear.axisCount = 2;
    linear.axis[0] = 7;
    linear.axis[1] = 8;
    linear.target[0] = 40.0;
    linear.target[1] = 50.0;
    linear.profile.type = ProfileType::Trapezoidal;
    linear.profile.velocity = defaultVelocity;
    linear.profile.acc = defaultAcceleration;
    linear.profile.dec = defaultAcceleration;
    linear.profile.startingVelocity = 0.0;
    linear.profile.endVelocity = 0.0;

    AxisSelection linearAxes{};
    linearAxes.axisCount = 2;
    linearAxes.axis[0] = 7;
    linearAxes.axis[1] = 8;

    result = coreMotion.motion->StartLinearIntplPos(&linear);
    if (result == 0) {
        result = coreMotion.motion->Wait(&linearAxes);
    }
    if (result != 0) {
        return result;
    }

    Motion::CenterAndLengthCircularIntplCommand circular{};
    circular.axis[0] = 6;
    circular.axis[1] = 7;
    circular.centerPos[0] = 50.0;
    circular.centerPos[1] = 50.0;
    circular.clockwise = 1;
    circular.arcLengthDegree = 360.0;
    circular.profile.type = ProfileType::Trapezoidal;
    circular.profile.velocity = defaultVelocity;
    circular.profile.acc = defaultAcceleration;
    circular.profile.dec = defaultAcceleration;
    circular.profile.startingVelocity = 0.0;
    circular.profile.endVelocity = 0.0;

    AxisSelection circularAxes{};
    circularAxes.axisCount = 2;
    circularAxes.axis[0] = 6;
    circularAxes.axis[1] = 7;

    result = coreMotion.motion->StartCircularIntplPos(&circular);
    if (result == 0) {
        result = coreMotion.motion->Wait(&circularAxes);
    }
    if (result != 0) {
        return result;
    }

    result = coreMotion.sync->SetSyncMasterSlave(6, 7);
    if (result != 0) {
        return result;
    }

    position.axis = 6;
    position.target = 60.0;
    result = coreMotion.motion->StartPos(&position);
    if (result == 0) {
        result = coreMotion.motion->Wait(position.axis);
    }

    const int resolveResult = coreMotion.sync->ResolveSync(7);
    if (resolveResult == 0) {
        // ResolveSync is applied on the following controller cycle.
        std::this_thread::sleep_for(std::chrono::milliseconds(20));
    }
    return result != 0 ? result : resolveResult;
}
