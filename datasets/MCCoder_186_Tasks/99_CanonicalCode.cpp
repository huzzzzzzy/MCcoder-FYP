#include "CoreMotionApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use equal acceleration and deceleration
// values of 10000 axis units per second squared. Use a velocity of 1000 axis
// units per second. Start the motion from rest and finish at zero velocity.

// E-Stop Level 1 Type is a system-wide scalar in the native WMX3
// EmergencyStopParam, although the task associates the check with Axis 9.
// Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask99(CoreMotion& coreMotion) {
    constexpr int axis = 9;

    Config::EmergencyStopParam parameters{};
    int result = coreMotion.config->GetEmergencyStopParam(&parameters);
    if (result != 0) {
        return result;
    }

    parameters.eStopLevel1Type = Config::EStopLevel1Type::DecServoOff;

    Config::EmergencyStopParam parameterErrors{};
    result = coreMotion.config->SetEmergencyStopParam(
        &parameters, &parameterErrors);
    if (result != 0) {
        return result;
    }

    Config::EmergencyStopParam readback{};
    result = coreMotion.config->GetEmergencyStopParam(&readback);
    if (result != 0) {
        return result;
    }

    const bool parameterMatches =
        readback.eStopLevel1Type == Config::EStopLevel1Type::DecServoOff;

    Motion::PosCommand move{};
    move.axis = axis;
    move.target = parameterMatches ? 99.9 : -99.9;
    move.profile.type = ProfileType::SCurve;
    move.profile.velocity = 1000.0;
    move.profile.acc = 10000.0;
    move.profile.dec = 10000.0;
    move.profile.startingVelocity = 0.0;
    move.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartPos(&move);
    if (result != 0) {
        return result;
    }
    return coreMotion.motion->Wait(axis);
}
