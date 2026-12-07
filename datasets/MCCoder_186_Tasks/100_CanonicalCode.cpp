#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Use a velocity of 1000 axis units per second. Start the motion from rest
// and finish at zero velocity.

// Axis Polarity is represented by a native char value. Use the single-axis
// parameter overload so settings for unrelated axes are not applied. Returns
// 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask100(CoreMotion& coreMotion) {
    constexpr int axis = 10;
    constexpr char requestedPolarity = static_cast<char>(-1);

    Config::AxisParam parameters{};
    int result = coreMotion.config->GetAxisParam(axis, &parameters);
    if (result != 0) {
        return result;
    }

    parameters.axisPolarity[axis] = requestedPolarity;

    Config::AxisParam parameterErrors{};
    result = coreMotion.config->SetAxisParam(
        axis, &parameters, &parameterErrors);
    if (result != 0) {
        return result;
    }

    Config::AxisParam readback{};
    result = coreMotion.config->GetAxisParam(axis, &readback);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand move{};
    move.axis = axis;
    move.target =
        readback.axisPolarity[axis] == requestedPolarity ? 100.0 : -10.0;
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
