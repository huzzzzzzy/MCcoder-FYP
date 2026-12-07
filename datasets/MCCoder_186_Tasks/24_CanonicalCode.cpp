#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask24(CoreMotion& coreMotion) {
    constexpr double distances[3][2] = {
        {100.0, -100.0},
        {-100.0, 0.0},
        {0.0, 100.0},
    };

    Motion::LinearIntplCommand command{};
    command.axisCount = 2;
    command.axis[0] = 4;
    command.axis[1] = 6;
    command.profile.type = ProfileType::Trapezoidal;
    command.profile.velocity = 900.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 4;
    axes.axis[1] = 6;

    for (const auto& distance : distances) {
        command.target[0] = distance[0];
        command.target[1] = distance[1];

        int result = coreMotion.motion->StartLinearIntplMov(&command);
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
