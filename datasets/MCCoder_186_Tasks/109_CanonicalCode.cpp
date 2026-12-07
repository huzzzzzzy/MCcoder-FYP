#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity. Use a velocity of
// 1000 axis units per second for the simultaneous final moves to (100, 200).

// The final two independent position commands are submitted with WMX3's
// native multi-axis StartPos overload so both axes start together. Returns 0
// on success, otherwise a native WMX3 error code.

int RunCanonicalTask109(AdvancedMotion& advancedMotion,
                        CoreMotion& coreMotion) {
    constexpr double defaultAcceleration = 10000.0;

    AdvMotion::PathIntplCommand path{};
    path.axis[0] = 9;
    path.axis[1] = 2;
    path.enableConstProfile = 1;
    path.numPoints = 4;
    path.profile[0].type = ProfileType::Trapezoidal;
    path.profile[0].velocity = 1200.0;
    path.profile[0].acc = defaultAcceleration;
    path.profile[0].dec = defaultAcceleration;
    path.profile[0].startingVelocity = 0.0;
    path.profile[0].endVelocity = 0.0;

    path.type[0] = AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][0] = -50.0;
    path.target[1][0] = -50.0;

    path.type[1] = AdvMotion::PathIntplSegmentType::Circular;
    path.target[0][1] = -100.0;
    path.target[1][1] = -100.0;
    path.centerPos[0][1] = 0.0;
    path.centerPos[1][1] = 0.0;
    path.direction[1] = -1;

    path.type[2] = AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][2] = 50.0;
    path.target[1][2] = 50.0;

    path.type[3] = AdvMotion::PathIntplSegmentType::Circular;
    path.target[0][3] = -100.0;
    path.target[1][3] = -100.0;
    path.centerPos[0][3] = 0.0;
    path.centerPos[1][3] = 0.0;
    path.direction[3] = 1;

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 9;
    axes.axis[1] = 2;

    int result = advancedMotion.advMotion->StartPathIntplPos(&path);
    if (result == 0) {
        result = coreMotion.motion->Wait(&axes);
    }
    if (result != 0) {
        return result;
    }

    Motion::LinearIntplCommand linear{};
    linear.axisCount = 2;
    linear.axis[0] = 9;
    linear.axis[1] = 2;
    linear.target[0] = 100.0;
    linear.target[1] = 200.0;
    linear.profile.type = ProfileType::Trapezoidal;
    linear.profile.velocity = 1000.0;
    linear.profile.acc = defaultAcceleration;
    linear.profile.dec = defaultAcceleration;
    linear.profile.startingVelocity = 0.0;
    linear.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartLinearIntplPos(&linear);
    if (result == 0) {
        result = coreMotion.motion->Wait(&axes);
    }
    if (result != 0) {
        return result;
    }

    Motion::CenterAndLengthCircularIntplCommand circular{};
    circular.axis[0] = 9;
    circular.axis[1] = 2;
    circular.centerPos[0] = 100.0;
    circular.centerPos[1] = 100.0;
    circular.clockwise = 1;
    circular.arcLengthDegree = 180.0;
    circular.profile.type = ProfileType::Trapezoidal;
    circular.profile.velocity = 1200.0;
    circular.profile.acc = defaultAcceleration;
    circular.profile.dec = defaultAcceleration;
    circular.profile.startingVelocity = 0.0;
    circular.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartCircularIntplPos(&circular);
    if (result == 0) {
        result = coreMotion.motion->Wait(&axes);
    }
    if (result != 0) {
        return result;
    }

    Motion::PosCommand simultaneousMoves[2]{};
    simultaneousMoves[0].axis = 9;
    simultaneousMoves[0].target = 100.0;
    simultaneousMoves[0].profile.type = ProfileType::Trapezoidal;
    simultaneousMoves[0].profile.velocity = 1000.0;
    simultaneousMoves[0].profile.acc = defaultAcceleration;
    simultaneousMoves[0].profile.dec = defaultAcceleration;
    simultaneousMoves[0].profile.startingVelocity = 0.0;
    simultaneousMoves[0].profile.endVelocity = 0.0;
    simultaneousMoves[1] = simultaneousMoves[0];
    simultaneousMoves[1].axis = 2;
    simultaneousMoves[1].target = 200.0;

    result = coreMotion.motion->StartPos(2U, simultaneousMoves);
    if (result == 0) {
        result = coreMotion.motion->Wait(&axes);
    }
    return result;
}
