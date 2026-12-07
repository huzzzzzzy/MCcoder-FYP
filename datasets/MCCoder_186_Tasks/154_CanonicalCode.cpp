#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use velocity 1000 and zero boundary
// velocities for every move. For Axes 1 through 4, use equal acceleration and
// deceleration of 10000. For Axis 5, also use equal acceleration and
// deceleration of 10000 and equal jerk ratios of 0.5. For Axis 6, use equal
// acceleration and deceleration times of 50 milliseconds and equal jerk
// ratios of 0.5.

// Executes the six requested profile demonstrations in sequence. Returns 0 on
// success, otherwise a native WMX3 error code.

int RunCanonicalTask154(CoreMotion& coreMotion) {
    Motion::PosCommand commands[6]{};

    commands[0].axis = 1;
    commands[0].target = 101.0;
    commands[0].profile.type = ProfileType::SCurve;
    commands[0].profile.velocity = 1000.0;
    commands[0].profile.acc = 10000.0;
    commands[0].profile.dec = 10000.0;
    commands[0].profile.startingVelocity = 0.0;
    commands[0].profile.endVelocity = 0.0;

    commands[1].axis = 2;
    commands[1].target = 202.0;
    commands[1].profile.type = ProfileType::Parabolic;
    commands[1].profile.velocity = 1000.0;
    commands[1].profile.acc = 10000.0;
    commands[1].profile.dec = 10000.0;
    commands[1].profile.startingVelocity = 0.0;
    commands[1].profile.endVelocity = 0.0;

    commands[2].axis = 3;
    commands[2].target = 303.0;
    commands[2].profile.type = ProfileType::Trapezoidal;
    commands[2].profile.velocity = 1000.0;
    commands[2].profile.acc = 10000.0;
    commands[2].profile.dec = 10000.0;
    commands[2].profile.startingVelocity = 0.0;
    commands[2].profile.endVelocity = 0.0;

    commands[3].axis = 4;
    commands[3].target = 404.0;
    commands[3].profile.type = ProfileType::Sin;
    commands[3].profile.velocity = 1000.0;
    commands[3].profile.acc = 10000.0;
    commands[3].profile.dec = 10000.0;
    commands[3].profile.startingVelocity = 0.0;
    commands[3].profile.endVelocity = 0.0;

    commands[4].axis = 5;
    commands[4].target = 505.0;
    commands[4].profile.type = ProfileType::AdvancedS;
    commands[4].profile.velocity = 1000.0;
    commands[4].profile.acc = 10000.0;
    commands[4].profile.dec = 10000.0;
    commands[4].profile.jerkAccRatio = 0.5;
    commands[4].profile.jerkDecRatio = 0.5;
    commands[4].profile.startingVelocity = 0.0;
    commands[4].profile.endVelocity = 0.0;

    commands[5].axis = 6;
    commands[5].target = 606.0;
    commands[5].profile.type = ProfileType::TimeAccJerkRatio;
    commands[5].profile.velocity = 1000.0;
    commands[5].profile.accTimeMilliseconds = 50.0;
    commands[5].profile.decTimeMilliseconds = 50.0;
    commands[5].profile.jerkAccRatio = 0.5;
    commands[5].profile.jerkDecRatio = 0.5;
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
