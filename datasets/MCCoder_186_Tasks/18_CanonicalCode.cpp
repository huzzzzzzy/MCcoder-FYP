#include "IOApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize WMX3 communication and the I/O module first.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask18(IO& io) {
    constexpr int byteAddress = 0;
    constexpr int bitAddress = 7;

    int result = io.SetOutBit(byteAddress, bitAddress, 1);
    if (result != 0) {
        return result;
    }

    std::this_thread::sleep_for(std::chrono::milliseconds(100));

    result = io.SetOutBit(byteAddress, bitAddress, 0);
    if (result != 0) {
        return result;
    }

    return 0;
}
