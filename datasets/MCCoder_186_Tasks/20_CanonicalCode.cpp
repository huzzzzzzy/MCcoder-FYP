#include "IOApi.h"

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// The caller must initialize WMX3 communication and the I/O module first.
// Returns 0 on success, otherwise a native WMX3 error code.
int RunCanonicalTask20(IO& io) {
    constexpr int byteAddress = 0;
    constexpr int bitAddress = 3;

    unsigned char inputValue = 0;
    int result = io.GetInBit(byteAddress, bitAddress, &inputValue);
    if (result != 0) {
        return result;
    }

    const unsigned char outputValue = inputValue == 1 ? 0 : 1;
    result = io.SetOutBit(byteAddress, bitAddress, outputValue);
    if (result != 0) {
        return result;
    }

    return 0;
}
