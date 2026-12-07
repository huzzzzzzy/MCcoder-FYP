#include "CoreMotionApi.h"
#include "EventApi.h"
#include "IOApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// Output 0.3 is first placed in the non-triggering state and then changed to
// zero after Event 9 is enabled, providing the required false-to-true event
// transition. Returns 0 on success, otherwise a native WMX3 error code.

int RunCanonicalTask39(EventControl& eventControl,
                       IO& io,
                       CoreMotion& coreMotion) {
    constexpr int axis = 9;
    constexpr int requestedEventId = 9;
    constexpr int byteAddress = 0;
    constexpr int bitAddress = 3;
    constexpr double defaultAcceleration = 10000.0;

    int result = io.SetOutBit(byteAddress, bitAddress, 1);
    if (result != 0) {
        return result;
    }

    IOEventInput input{};
    input.inputFunction = IOEventInput::IOEventInputType::NotIOBit;
    input.input.notIOBit.ioSourceType = IOSourceType::Output;
    input.input.notIOBit.byteAddress = byteAddress;
    input.input.notIOBit.bitAddress = bitAddress;

    CoreMotionEventOutput output{};
    output.outputFunction =
        CoreMotionEventOutput::CoreMotionEventOutputType::StartSinglePos;
    output.output.startSinglePos.axis = axis;
    output.output.startSinglePos.type = ProfileType::Trapezoidal;
    output.output.startSinglePos.target = 160.0;
    output.output.startSinglePos.velocity = 1000.0;
    output.output.startSinglePos.acc = defaultAcceleration;
    output.output.startSinglePos.dec = defaultAcceleration;

    // Recover a requested ID left behind by an interrupted earlier run.
    eventControl.EnableEvent(requestedEventId, 0);
    eventControl.RemoveEvent(requestedEventId);
    std::this_thread::sleep_for(std::chrono::milliseconds(10));

    int eventId = -1;
    result = eventControl.SetEvent(
        &eventId, &input, &output, requestedEventId);
    if (result != 0) {
        return result;
    }

    result = eventControl.EnableEvent(eventId, 1);
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
        result = io.SetOutBit(byteAddress, bitAddress, 0);
    }
    if (result == 0) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
        result = coreMotion.motion->Wait(axis);
    }

    const int removeResult = eventControl.RemoveEvent(eventId);
    return result != 0 ? result : removeResult;
}
