#include "CoreMotionApi.h"

#include <cmath>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal profile with velocity 1000,
// equal acceleration and deceleration of 10000, and zero boundary velocities
// for the Axis 4 moves. For the Axis 6 move, use a second velocity of 5000,
// equal acceleration and deceleration of 10000, equal jerk ratios of 0.5, and
// zero boundary velocities.

// Actual position is compared as a floating point status with a small
// tolerance. Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask161(CoreMotion& coreMotion) {
    constexpr int statusAxis = 4;
    constexpr double comparisonTolerance = 1.0e-9;

    Motion::PosCommand command{};
    command.axis = statusAxis;
    command.target = 300.0;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    int result = coreMotion.motion->StartPos(&command);
    if (result == 0) {
        result = coreMotion.motion->Wait(statusAxis);
    }
    if (result != 0) {
        return result;
    }

    CoreMotionStatus status{};
    result = coreMotion.GetStatus(&status);
    if (result != 0) {
        return result;
    }

    command.target =
        std::abs(status.axesStatus[statusAxis].actualPos - 200.0) <=
                comparisonTolerance
            ? 50.0
            : -50.0;
    result = coreMotion.motion->StartPos(&command);
    if (result == 0) {
        result = coreMotion.motion->Wait(statusAxis);
    }
    if (result != 0) {
        return result;
    }

    constexpr int twoVelocityAxis = 6;
    Motion::PosCommand twoVelocity{};
    twoVelocity.axis = twoVelocityAxis;
    twoVelocity.target = 111.0;
    twoVelocity.profile.type = ProfileType::TwoVelocityJerkRatio;
    twoVelocity.profile.velocity = 1000.0;
    twoVelocity.profile.acc = 10000.0;
    twoVelocity.profile.dec = 10000.0;
    twoVelocity.profile.jerkAccRatio = 0.5;
    twoVelocity.profile.jerkDecRatio = 0.5;
    twoVelocity.profile.startingVelocity = 0.0;
    twoVelocity.profile.endVelocity = 0.0;
    twoVelocity.profile.secondVelocity = 5000.0;

    result = coreMotion.motion->StartPos(&twoVelocity);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(twoVelocityAxis);
}
