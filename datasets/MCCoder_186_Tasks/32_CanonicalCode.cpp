#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Start the motion from rest and finish at zero velocity. Use the stated
// velocity of 1000 for all four circular segments.

// Apply that velocity to the complete sequence. Returns 0 on success,
// otherwise a native WMX3 error code.

int RunCanonicalTask32(CoreMotion& coreMotion) {
    struct CircularStep {
        double centerX;
        double centerY;
        int clockwise;
    };

    constexpr CircularStep steps[] = {
        {50.0, 0.0, 0},
        {75.0, 0.0, 0},
        {25.0, 0.0, 1},
        {50.0, 0.0, 1},
    };

    Motion::CenterAndLengthCircularIntplCommand command{};
    command.axis[0] = 2;
    command.axis[1] = 3;
    command.arcLengthDegree = 180.0;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 2;
    axes.axis[1] = 3;

    for (const CircularStep& step : steps) {
        command.centerPos[0] = step.centerX;
        command.centerPos[1] = step.centerY;
        command.clockwise = step.clockwise;

        int result = coreMotion.motion->StartCircularIntplPos(&command);
        if (result != 0) {
            return result;
        }

        result = coreMotion.motion->Wait(&axes);
        if (result != 0) {
            return result;
        }
    }

    return 0;
}
