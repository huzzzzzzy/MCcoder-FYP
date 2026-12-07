#include "CoreMotionApi.h"

#include <cmath>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The requested Actual Torque and Pos Cmd values are read from Axis 12 after
// it reaches 101. Although those statuses have different physical dimensions,
// the literal requested equality test is preserved with a small floating-point
// tolerance. The conditional motion itself is explicitly assigned to Axis 1.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask173(CoreMotion& coreMotion) {
    constexpr int statusAxis = 12;
    constexpr int conditionalAxis = 1;
    constexpr double comparisonTolerance = 1.0e-9;

    Motion::PosCommand command{};
    command.axis = statusAxis;
    command.target = 101.0;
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

    const CoreMotionAxisStatus& axisStatus = status.axesStatus[statusAxis];
    command.axis = conditionalAxis;
    command.target =
        std::abs(axisStatus.actualTorque - axisStatus.posCmd) <=
                comparisonTolerance
            ? 201.0
            : -201.0;

    result = coreMotion.motion->StartPos(&command);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(conditionalAxis);
}
