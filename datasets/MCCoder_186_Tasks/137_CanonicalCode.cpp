#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: For Axis 3, use velocity 1000, equal
// acceleration and deceleration of 10000, a moving-average time of 50
// milliseconds, and zero boundary velocities. For Axis 4, use velocity 1000,
// acceleration time 50 milliseconds, deceleration time 150 milliseconds,
// equal jerk ratios of 0.5, and zero boundary velocities. For Axis 5, use
// velocity 1000, equal acceleration and deceleration times of 50
// milliseconds, equal jerk ratios of 0.5, and zero boundary velocities. For
// Axis 6, use velocity 1000, second velocity 5000, equal acceleration and
// deceleration of 10000, and zero boundary velocities. For the
// Constant-Deceleration move on Axis 7, start at velocity 10000 and end at
// velocity 2000.

// Executes the five requested moves in order. ConstantDec intentionally uses
// only starting/end velocity because velocity, acceleration, and deceleration
// are not parameters of that profile. Returns 0 on success, otherwise a
// native WMX3 error code.

int RunCanonicalTask137(CoreMotion& coreMotion) {
    Motion::PosCommand commands[5]{};

    commands[0].axis = 3;
    commands[0].target = 303.0;
    commands[0].profile.type = ProfileType::TrapezoidalMAT;
    commands[0].profile.velocity = 1000.0;
    commands[0].profile.acc = 10000.0;
    commands[0].profile.dec = 10000.0;
    commands[0].profile.movingAverageTimeMilliseconds = 50.0;
    commands[0].profile.startingVelocity = 0.0;
    commands[0].profile.endVelocity = 0.0;

    commands[1].axis = 4;
    commands[1].target = 404.0;
    commands[1].profile.type = ProfileType::ParabolicVelocity;
    commands[1].profile.velocity = 1000.0;
    commands[1].profile.accTimeMilliseconds = 50.0;
    commands[1].profile.decTimeMilliseconds = 150.0;
    commands[1].profile.jerkAccRatio = 0.5;
    commands[1].profile.jerkDecRatio = 0.5;
    commands[1].profile.startingVelocity = 0.0;
    commands[1].profile.endVelocity = 0.0;

    commands[2].axis = 5;
    commands[2].target = -505.0;
    commands[2].profile.type = ProfileType::TimeAccAdvancedS;
    commands[2].profile.velocity = 1000.0;
    commands[2].profile.accTimeMilliseconds = 50.0;
    commands[2].profile.decTimeMilliseconds = 50.0;
    commands[2].profile.jerkAccRatio = 0.5;
    commands[2].profile.jerkDecRatio = 0.5;
    commands[2].profile.startingVelocity = 0.0;
    commands[2].profile.endVelocity = 0.0;

    commands[3].axis = 6;
    commands[3].target = -606.0;
    commands[3].profile.type = ProfileType::TwoVelocityTrapezoidal;
    commands[3].profile.velocity = 1000.0;
    commands[3].profile.acc = 10000.0;
    commands[3].profile.dec = 10000.0;
    commands[3].profile.startingVelocity = 0.0;
    commands[3].profile.endVelocity = 0.0;
    commands[3].profile.secondVelocity = 5000.0;

    commands[4].axis = 7;
    commands[4].target = 707.0;
    commands[4].profile.type = ProfileType::ConstantDec;
    commands[4].profile.startingVelocity = 10000.0;
    commands[4].profile.endVelocity = 2000.0;

    for (Motion::PosCommand& command : commands) {
        int result = coreMotion.motion->StartPos(&command);
        if (result != 0) {
            return result;
        }
        result = coreMotion.motion->Wait(command.axis);
        if (result != 0) {
            return result;
        }
    }
    return 0;
}
