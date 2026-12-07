#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Apply the five profiles to the five targets
// in the stated order. For the Time-Acceleration Advanced-S move, use
// velocity 1000, equal acceleration and deceleration times of 50
// milliseconds, equal jerk ratios of 0.5, and zero boundary velocities. For
// the Two-Velocity Trapezoidal move, use velocity 1000, second velocity 5000,
// equal acceleration and deceleration of 10000, and zero boundary velocities.
// For the Constant-Deceleration move, start at velocity 10000 and end at
// velocity 2000. For the Parabolic-Velocity move, use velocity 1000,
// acceleration time 50 milliseconds, deceleration time 150 milliseconds,
// equal jerk ratios of 0.5, and zero boundary velocities. For the final
// Jerk-Ratio Fixed-Velocity-S move, use velocity 1000, equal acceleration and
// deceleration of 10000, equal jerk ratios of 0.5, and zero boundary
// velocities.

// Executes the five Axis 10 moves sequentially in the order stated.
// ConstantDec uses only its starting/end velocity parameters by design.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask138(CoreMotion& coreMotion) {
    constexpr int axis = 10;
    Motion::PosCommand commands[5]{};

    commands[0].axis = axis;
    commands[0].target = -10.0;
    commands[0].profile.type = ProfileType::TimeAccAdvancedS;
    commands[0].profile.velocity = 1000.0;
    commands[0].profile.accTimeMilliseconds = 50.0;
    commands[0].profile.decTimeMilliseconds = 50.0;
    commands[0].profile.jerkAccRatio = 0.5;
    commands[0].profile.jerkDecRatio = 0.5;
    commands[0].profile.startingVelocity = 0.0;
    commands[0].profile.endVelocity = 0.0;

    commands[1].axis = axis;
    commands[1].target = 20.0;
    commands[1].profile.type = ProfileType::TwoVelocityTrapezoidal;
    commands[1].profile.velocity = 1000.0;
    commands[1].profile.acc = 10000.0;
    commands[1].profile.dec = 10000.0;
    commands[1].profile.startingVelocity = 0.0;
    commands[1].profile.endVelocity = 0.0;
    commands[1].profile.secondVelocity = 5000.0;

    commands[2].axis = axis;
    commands[2].target = -30.0;
    commands[2].profile.type = ProfileType::ConstantDec;
    commands[2].profile.startingVelocity = 10000.0;
    commands[2].profile.endVelocity = 2000.0;

    commands[3].axis = axis;
    commands[3].target = 40.0;
    commands[3].profile.type = ProfileType::ParabolicVelocity;
    commands[3].profile.velocity = 1000.0;
    commands[3].profile.accTimeMilliseconds = 50.0;
    commands[3].profile.decTimeMilliseconds = 150.0;
    commands[3].profile.jerkAccRatio = 0.5;
    commands[3].profile.jerkDecRatio = 0.5;
    commands[3].profile.startingVelocity = 0.0;
    commands[3].profile.endVelocity = 0.0;

    commands[4].axis = axis;
    commands[4].target = 0.0;
    commands[4].profile.type = ProfileType::JerkRatioFixedVelocityS;
    commands[4].profile.velocity = 1000.0;
    commands[4].profile.acc = 10000.0;
    commands[4].profile.dec = 10000.0;
    commands[4].profile.jerkAccRatio = 0.5;
    commands[4].profile.jerkDecRatio = 0.5;
    commands[4].profile.startingVelocity = 0.0;
    commands[4].profile.endVelocity = 0.0;

    for (Motion::PosCommand& command : commands) {
        int result = coreMotion.motion->StartPos(&command);
        if (result != 0) {
            return result;
        }
        result = coreMotion.motion->Wait(axis);
        if (result != 0) {
            return result;
        }
    }
    return 0;
}
