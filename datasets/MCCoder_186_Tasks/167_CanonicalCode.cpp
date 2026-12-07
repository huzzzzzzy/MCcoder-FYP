#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use velocity 1000 and zero boundary
// velocities for all six moves. For Axis 1, use equal acceleration and
// deceleration times of 50 milliseconds and equal jerk ratios of 0.5. For
// Axis 2, use equal acceleration and deceleration of 10000 and equal jerk
// ratios of 0.5. For Axis 3, use equal acceleration and deceleration of 10000
// and a moving-average time of 50 milliseconds. For Axis 4, use equal
// acceleration and deceleration times of 50 milliseconds. For Axis 5, use
// equal acceleration and deceleration of 10000 and equal jerk ratios of 0.5.
// For Axis 6, use equal acceleration and deceleration of 10000 and equal jerk
// limits of 1000 axis units per second cubed.

// Executes the six requested moves sequentially. Returns 0 on success,
// otherwise a native WMX3 error code.

int RunCanonicalTask167(CoreMotion& coreMotion) {
    Motion::PosCommand commands[6]{};

    commands[0].axis = 1;
    commands[0].target = 101.0;
    commands[0].profile.type = ProfileType::TimeAccJerkRatio;
    commands[0].profile.velocity = 1000.0;
    commands[0].profile.accTimeMilliseconds = 50.0;
    commands[0].profile.decTimeMilliseconds = 50.0;
    commands[0].profile.jerkAccRatio = 0.5;
    commands[0].profile.jerkDecRatio = 0.5;
    commands[0].profile.startingVelocity = 0.0;
    commands[0].profile.endVelocity = 0.0;

    commands[1].axis = 2;
    commands[1].target = 202.0;
    commands[1].profile.type = ProfileType::JerkRatio;
    commands[1].profile.velocity = 1000.0;
    commands[1].profile.acc = 10000.0;
    commands[1].profile.dec = 10000.0;
    commands[1].profile.jerkAccRatio = 0.5;
    commands[1].profile.jerkDecRatio = 0.5;
    commands[1].profile.startingVelocity = 0.0;
    commands[1].profile.endVelocity = 0.0;

    commands[2].axis = 3;
    commands[2].target = 303.0;
    commands[2].profile.type = ProfileType::TrapezoidalMAT;
    commands[2].profile.velocity = 1000.0;
    commands[2].profile.acc = 10000.0;
    commands[2].profile.dec = 10000.0;
    commands[2].profile.movingAverageTimeMilliseconds = 50.0;
    commands[2].profile.startingVelocity = 0.0;
    commands[2].profile.endVelocity = 0.0;

    commands[3].axis = 4;
    commands[3].target = 404.0;
    commands[3].profile.type = ProfileType::TimeAccTrapezoidal;
    commands[3].profile.velocity = 1000.0;
    commands[3].profile.accTimeMilliseconds = 50.0;
    commands[3].profile.decTimeMilliseconds = 50.0;
    commands[3].profile.startingVelocity = 0.0;
    commands[3].profile.endVelocity = 0.0;

    commands[4].axis = 5;
    commands[4].target = 505.0;
    commands[4].profile.type = ProfileType::JerkRatioFixedVelocityS;
    commands[4].profile.velocity = 1000.0;
    commands[4].profile.acc = 10000.0;
    commands[4].profile.dec = 10000.0;
    commands[4].profile.jerkAccRatio = 0.5;
    commands[4].profile.jerkDecRatio = 0.5;
    commands[4].profile.startingVelocity = 0.0;
    commands[4].profile.endVelocity = 0.0;

    commands[5].axis = 6;
    commands[5].target = 606.0;
    commands[5].profile.type = ProfileType::JerkLimitedFixedVelocityT;
    commands[5].profile.velocity = 1000.0;
    commands[5].profile.acc = 10000.0;
    commands[5].profile.dec = 10000.0;
    commands[5].profile.jerkAcc = 1000.0;
    commands[5].profile.jerkDec = 1000.0;
    commands[5].profile.startingVelocity = 0.0;
    commands[5].profile.endVelocity = 0.0;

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
