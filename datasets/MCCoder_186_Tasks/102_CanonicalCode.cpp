#include "CoreMotionApi.h"

#include <cmath>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Moves Axes 2 and 4 together, evaluates their commanded-position difference,
// and then selects the common target for the second move.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask102(CoreMotion& coreMotion) {
    constexpr int axis2 = 2;
    constexpr int axis4 = 4;
    constexpr double expectedDifference = 90.0;
    constexpr double comparisonTolerance = 1.0e-9;

    Motion::PosCommand command{};
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 0.0;
    command.profile.endVelocity = 0.0;

    command.axis = axis2;
    command.target = 200.0;
    int result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }

    command.axis = axis4;
    command.target = 110.0;
    result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = axis2;
    axes.axis[1] = axis4;
    result = coreMotion.motion->Wait(&axes);
    if (result != 0) {
        return result;
    }

    CoreMotionStatus status{};
    result = coreMotion.GetStatus(&status);
    if (result != 0) {
        return result;
    }

    const double difference =
        status.axesStatus[axis2].posCmd - status.axesStatus[axis4].posCmd;
    const double finalTarget =
        std::abs(difference - expectedDifference) <= comparisonTolerance
            ? 300.0
            : 50.0;

    command.axis = axis2;
    command.target = finalTarget;
    result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }

    command.axis = axis4;
    result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(&axes);
}
