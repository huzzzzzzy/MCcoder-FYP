#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// A 60-second timeout prevents an unavailable home signal from blocking the
// caller indefinitely. Once the temporary 8.8 setting is attempted, the Home
// Position is set to 0 on every subsequent exit path.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask93(CoreMotion& coreMotion) {
    constexpr int axis = 3;
    constexpr unsigned int homingTimeoutMilliseconds = 60000U;

    Config::HomeParam parameters{};
    int result = coreMotion.config->GetHomeParam(axis, &parameters);
    if (result != 0) {
        return result;
    }

    Config::HomeParam parameterErrors{};
    parameters.homePosition = 8.8;
    result = coreMotion.config->SetHomeParam(
        axis, &parameters, &parameterErrors);
    bool homingStarted = false;
    if (result == 0) {
        result = coreMotion.home->StartHome(axis);
        homingStarted = result == 0;
    }
    if (result == 0) {
        result = coreMotion.motion->Wait(
            axis, homingTimeoutMilliseconds);
    }

    int stopResult = 0;
    int stopWaitResult = 0;
    if (homingStarted && result != 0) {
        stopResult = coreMotion.motion->Stop(axis);
        if (stopResult == 0) {
            stopWaitResult = coreMotion.motion->Wait(axis, 10000U);
        }
    }

    parameters.homePosition = 0.0;
    const int resetResult = coreMotion.config->SetHomeParam(
        axis, &parameters, &parameterErrors);
    if (result != 0) {
        return result;
    }
    if (stopResult != 0) {
        return stopResult;
    }
    if (stopWaitResult != 0) {
        return stopWaitResult;
    }
    return resetResult;
}
