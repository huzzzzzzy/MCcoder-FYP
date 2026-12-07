#include "IOApi.h"
#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

namespace {

// Hold the low output through complete communication samples so the next
// high write cannot merge with it before the controller/log observes it.
int WaitForTask19LowOutput(IO& io, CoreMotion& coreMotion, int byte, int bit) {
    CoreMotionStatus status{};
    int result = coreMotion.GetStatus(&status);
    if (result != 0) {
        return result;
    }
    const auto initialCycle = status.cycleCounter[0];
    const auto deadline = std::chrono::steady_clock::now() + std::chrono::seconds(2);
    while (std::chrono::steady_clock::now() < deadline) {
        unsigned char value = 1;
        result = io.GetOutBit(byte, bit, &value);
        if (result != 0) {
            return result;
        }
        result = coreMotion.GetStatus(&status);
        if (result != 0) {
            return result;
        }
        if (value == 0 && status.cycleCounter[0] >= initialCycle + 2) {
            return 0;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(1));
    }
    return -1;
}

}  // namespace

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize WMX3 communication and the I/O module first.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask19(IO& io, CoreMotion& coreMotion) {
    constexpr int byteAddress = 1;
    constexpr int bitAddress = 1;
    constexpr int cycleCount = 5;

    for (int cycle = 0; cycle < cycleCount; ++cycle) {
        int result = io.SetOutBit(byteAddress, bitAddress, 1);
        if (result != 0) {
            return result;
        }

        std::this_thread::sleep_for(std::chrono::milliseconds(200));

        result = io.SetOutBit(byteAddress, bitAddress, 0);
        if (result != 0) {
            return result;
        }
        result = WaitForTask19LowOutput(io, coreMotion, byteAddress, bitAddress);
        if (result != 0) {
            return result;
        }
    }

    return 0;
}
