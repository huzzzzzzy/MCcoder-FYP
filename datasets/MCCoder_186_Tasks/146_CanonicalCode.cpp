#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// "S profile" is the native WMX3 SCurve profile. The stated profile
// parameters apply to each of the two sequential absolute moves.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask146(CoreMotion& coreMotion) {
    constexpr int axis = 4;
    constexpr double targets[] = {144.0, 0.0};

    Motion::PosCommand command{};
    command.axis = axis;
    command.profile.type = ProfileType::SCurve;
    command.profile.velocity = 1000.0;
    command.profile.acc = 10000.0;
    command.profile.dec = 10000.0;
    command.profile.startingVelocity = 30.0;
    command.profile.endVelocity = 0.0;

    for (const double target : targets) {
        command.target = target;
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
