#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: For Axis 1, use equal acceleration and
// deceleration of 10000 and zero boundary velocities. For Axis 2, also use
// velocity 1000, equal acceleration and deceleration of 10000, and zero
// boundary velocities. For Axis 3, use velocity 1000, equal acceleration and
// deceleration times of 50 milliseconds, equal jerk ratios of 0.5, and zero
// boundary velocities. For Axis 4, use velocity 1000, equal acceleration and
// deceleration of 10000, equal jerk limits of 11000 axis units per second
// cubed, and zero boundary velocities.

// Executes the four requested profile demonstrations in sequence. Returns 0
// on success, otherwise a native WMX3 error code.

int RunCanonicalTask121(CoreMotion& coreMotion) {
    Motion::PosCommand commands[4]{};

    commands[0].axis = 1;
    commands[0].target = 101.0;
    commands[0].profile.type = ProfileType::SCurve;
    commands[0].profile.velocity = 1000.0;
    commands[0].profile.acc = 10000.0;
    commands[0].profile.dec = 10000.0;
    commands[0].profile.startingVelocity = 0.0;
    commands[0].profile.endVelocity = 0.0;

    commands[1].axis = 2;
    commands[1].target = -202.0;
    commands[1].profile.type = ProfileType::Parabolic;
    commands[1].profile.velocity = 1000.0;
    commands[1].profile.acc = 10000.0;
    commands[1].profile.dec = 10000.0;
    commands[1].profile.startingVelocity = 0.0;
    commands[1].profile.endVelocity = 0.0;

    commands[2].axis = 3;
    commands[2].target = 303.0;
    commands[2].profile.type = ProfileType::TimeAccAdvancedS;
    commands[2].profile.velocity = 1000.0;
    commands[2].profile.accTimeMilliseconds = 50.0;
    commands[2].profile.decTimeMilliseconds = 50.0;
    commands[2].profile.jerkAccRatio = 0.5;
    commands[2].profile.jerkDecRatio = 0.5;
    commands[2].profile.startingVelocity = 0.0;
    commands[2].profile.endVelocity = 0.0;

    commands[3].axis = 4;
    commands[3].target = -404.0;
    commands[3].profile.type = ProfileType::JerkLimitedFixedVelocityS;
    commands[3].profile.velocity = 1000.0;
    commands[3].profile.acc = 10000.0;
    commands[3].profile.dec = 10000.0;
    commands[3].profile.jerkAcc = 11000.0;
    commands[3].profile.jerkDec = 11000.0;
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
