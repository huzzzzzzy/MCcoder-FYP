#include "CyclicBufferApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize CyclicBuffer and prepare Axis 9 first.
// The cyclic buffer opened here is closed on every post-open path.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask29(CyclicBuffer& cyclicBuffer) {
    constexpr int axis = 9;

    // A prior interrupted run may have left this per-axis buffer open.
    // Close is intentionally best-effort before creating this run's buffer.
    cyclicBuffer.CloseCyclicBuffer(axis);
    std::this_thread::sleep_for(std::chrono::milliseconds(10));

    int result = cyclicBuffer.OpenCyclicBuffer(axis, 1024);
    if (result != 0) {
        return result;
    }

    result = cyclicBuffer.Execute(axis);

    CyclicBufferSingleAxisCommand command{};
    if (result == 0) {
        command.type = CyclicBufferCommandType::AbsolutePos;
        command.intervalCycles = 100;
        command.command = 60.0;
        result = cyclicBuffer.AddCommand(axis, &command);
    }

    if (result == 0) {
        command.type = CyclicBufferCommandType::RelativePos;
        command.intervalCycles = 100;
        command.command = 140.0;
        result = cyclicBuffer.AddCommand(axis, &command);
    }

    if (result == 0) {
        command.type = CyclicBufferCommandType::AbsolutePos;
        command.intervalCycles = 200;
        command.command = -100.0;
        result = cyclicBuffer.AddCommand(axis, &command);
    }

    CyclicBufferSingleAxisStatus status{};
    while (result == 0) {
        result = cyclicBuffer.GetStatus(axis, &status);
        if (result != 0 || status.remainCount == 0) {
            break;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(1));
    }

    const int closeResult = cyclicBuffer.CloseCyclicBuffer(axis);
    return result != 0 ? result : closeResult;
}
