#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: For Axis 1, use equal acceleration and
// deceleration times of 50 milliseconds, equal jerk ratios of 0.5, and zero
// boundary velocities. For Axis 2, use equal acceleration and deceleration of
// 10000, equal jerk ratios of 0.5, and zero boundary velocities. For Axis 3,
// use equal acceleration and deceleration of 10000, a moving-average time of
// 50 milliseconds, and zero boundary velocities. For Axis 4, use an
// acceleration time of 50 milliseconds, a deceleration time of 150
// milliseconds, equal jerk ratios of 0.5, and zero boundary velocities.

// Executes the four requested moves sequentially. Returns 0 on success,
// otherwise a native WMX3 error code.

int RunCanonicalTask149(CoreMotion& coreMotion) {
    Motion::PosCommand commands[4]{};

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
    commands[3].profile.type = ProfileType::ParabolicVelocity;
    commands[3].profile.velocity = 1000.0;
    commands[3].profile.accTimeMilliseconds = 50.0;
    commands[3].profile.decTimeMilliseconds = 150.0;
    commands[3].profile.jerkAccRatio = 0.5;
    commands[3].profile.jerkDecRatio = 0.5;
    commands[3].profile.startingVelocity = 0.0;
    commands[3].profile.endVelocity = 0.0;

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
