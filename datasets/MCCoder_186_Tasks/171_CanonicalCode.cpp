#include "CoreMotionApi.h"

#include <cmath>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Use a velocity of 1000 axis units per second. Start the motion
// from rest and finish at zero velocity.

// Reads the requested Axis 1 status before the first motion, then takes a new
// coherent snapshot after reaching 101. Position-command and actual-position
// statuses are compared with a small floating-point tolerance. Returns 0 on
// success, otherwise a native WMX3 error code.

int RunCanonicalTask171(CoreMotion& coreMotion) {
    constexpr int axis = 1;
    constexpr double comparisonTolerance = 1.0e-9;

    CoreMotionStatus initialStatus{};
    int result = coreMotion.GetStatus(&initialStatus);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand command{};
    command.axis = axis;
    command.target = 101.0;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&command);
    if (result == 0) {
        result = coreMotion.motion->Wait(axis);
    }
    if (result != 0) {
        return result;
    }

    CoreMotionStatus completedStatus{};
    result = coreMotion.GetStatus(&completedStatus);
    if (result != 0) {
        return result;
    }

    const CoreMotionAxisStatus& axisStatus =
        completedStatus.axesStatus[axis];
    command.target =
        std::abs(axisStatus.posCmd - axisStatus.actualPos) <=
                comparisonTolerance
            ? 201.0
            : -201.0;

    result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
