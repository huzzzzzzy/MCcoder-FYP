#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// ConstantDec derives each motion's acceleration/deceleration from its target
// and boundary velocities, so velocity, acc, and dec are intentionally unset.
// The four absolute moves execute sequentially in the requested order.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask180(CoreMotion& coreMotion) {
    constexpr int axis = 3;
    constexpr double targets[] = {30.0, 0.0, 30.0, 0.0};

    for (const double target : targets) {
        Motion::PosCommand command{};
        command.axis = axis;
        command.target = target;
        command.profile.type = ProfileType::ConstantDec;
        command.profile.startingVelocity = 100.0;
        command.profile.endVelocity = 0.0;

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
