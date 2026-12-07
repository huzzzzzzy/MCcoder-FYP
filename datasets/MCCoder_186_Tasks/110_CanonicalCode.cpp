#include "AdvancedMotionApi.h"
#include "ApiBufferApi.h"
#include "CoreMotionApi.h"
#include "IOApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

namespace {

// Hold the low output through complete communication samples so the next
// high write cannot merge with it before the controller/log observes it.
int WaitForTask110LowOutput(IO& io, CoreMotion& coreMotion, int byte, int bit) {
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

namespace {

int WaitForApiBufferToDrain(ApiBuffer& apiBuffer, unsigned int channel) {
    constexpr int maxPollCount = 1000;
    ApiBufferStatus status{};

    for (int poll = 0; poll < maxPollCount; ++poll) {
        const int result = apiBuffer.GetStatus(channel, &status);
        if (result != 0) {
            return result;
        }
        if (status.errorCount > 0) {
            return status.errorLog[0].errorCode;
        }
        if (status.remainingBlockCount == 0 &&
            status.execBlockCount >= status.blockCount) {
            return 0;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    return -1;
}

}  // namespace

// Completed task specification: Start the motion from rest and finish at zero
// velocity. For the initial Axis 7 and Axis 8 moves, use velocity 1000, equal
// acceleration and deceleration of 10000, and zero boundary velocities. For
// the linear interpolation and spline, also use equal acceleration and
// deceleration of 10000 and zero boundary velocities.

// The API buffer records the first numbered operation. The spline buffer and
// API buffer are freed on every post-creation path, and output 3.1 is left
// low. Returns -1 on API-buffer timeout or a WMX3 error code.

int RunCanonicalTask110(ApiBuffer& apiBuffer,
                        AdvancedMotion& advancedMotion,
                        IO& io,
                        CoreMotion& coreMotion) {
    constexpr unsigned int apiBufferChannel = 0U;
    constexpr unsigned int apiBufferSize = 3U * 1024U * 1024U;
    constexpr int splineChannel = 0;
    constexpr double defaultAcceleration = 10000.0;

    AxisSelection axes{};
    axes.axisCount = 2;
    axes.axis[0] = 7;
    axes.axis[1] = 8;

    int result = apiBuffer.CreateApiBuffer(
        apiBufferChannel, apiBufferSize);
    if (result != 0) {
        return result;
    }

    result = apiBuffer.StartRecordBufferChannel(apiBufferChannel);
    if (result != 0) {
        const int freeResult = apiBuffer.FreeApiBuffer(apiBufferChannel);
        return result != 0 ? result : freeResult;
    }

    Motion::PosCommand initialMoves[2]{};
    initialMoves[0].axis = 7;
    initialMoves[0].target = 150.0;
    initialMoves[0].profile.type = ProfileType::Trapezoidal;
    initialMoves[0].profile.velocity = 1000.0;
    initialMoves[0].profile.acc = defaultAcceleration;
    initialMoves[0].profile.dec = defaultAcceleration;
    initialMoves[0].profile.startingVelocity = 0.0;
    initialMoves[0].profile.endVelocity = 0.0;
    initialMoves[1] = initialMoves[0];
    initialMoves[1].axis = 8;
    initialMoves[1].target = 180.0;

    result = coreMotion.motion->StartPos(2U, initialMoves);
    if (result == 0) {
        result = coreMotion.motion->Wait(&axes);
    }

    const int endRecordResult = apiBuffer.EndRecordBufferChannel();
    if (result == 0) {
        result = endRecordResult;
    }

    ApiBufferOptions options{};
    if (result == 0) {
        result = apiBuffer.GetOptions(apiBufferChannel, &options);
    }
    if (result == 0) {
        options.stopOnError = true;
        result = apiBuffer.SetOptions(apiBufferChannel, &options);
    }

    bool executionAttempted = false;
    if (result == 0) {
        executionAttempted = true;
        result = apiBuffer.Execute(apiBufferChannel);
    }
    if (result == 0) {
        result = WaitForApiBufferToDrain(apiBuffer, apiBufferChannel);
    }
    if (result == 0) {
        // A drained API buffer means all blocks were dispatched; explicitly
        // wait until both recorded moves have returned the axes to Idle.
        result = coreMotion.motion->Wait(&axes);
    }

    int haltResult = 0;
    if (executionAttempted) {
        haltResult = apiBuffer.Halt(apiBufferChannel);
    }
    const int freeApiBufferResult =
        apiBuffer.FreeApiBuffer(apiBufferChannel);

    if (result != 0) {
        return result;
    }
    if (haltResult != 0) {
        return haltResult;
    }
    if (freeApiBufferResult != 0) {
        return freeApiBufferResult;
    }

    Motion::LinearIntplCommand linear{};
    linear.axisCount = 2;
    linear.axis[0] = 7;
    linear.axis[1] = 8;
    linear.target[0] = 191.0;
    linear.target[1] = 222.0;
    linear.profile.type = ProfileType::Trapezoidal;
    linear.profile.velocity = 1000.0;
    linear.profile.acc = defaultAcceleration;
    linear.profile.dec = defaultAcceleration;
    linear.profile.startingVelocity = 0.0;
    linear.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartLinearIntplPos(&linear);
    if (result == 0) {
        result = coreMotion.motion->Wait(&axes);
    }
    if (result != 0) {
        return result;
    }

    result = advancedMotion.advMotion->CreateSplineBuffer(
        splineChannel, 100);
    if (result != 0) {
        return result;
    }

    AdvMotion::ProfileSplineCommand spline{};
    spline.dimensionCount = 2;
    spline.axis[0] = 7;
    spline.axis[1] = 8;
    spline.profile.type = ProfileType::Trapezoidal;
    spline.profile.velocity = 1600.0;
    spline.profile.acc = defaultAcceleration;
    spline.profile.dec = defaultAcceleration;
    spline.profile.startingVelocity = 0.0;
    spline.profile.endVelocity = 0.0;

    constexpr unsigned int splinePointCount = 5U;
    constexpr double positions[splinePointCount][2] = {
        {0.0, 0.0},
        {25.0, -50.0},
        {50.0, 0.0},
        {75.0, 50.0},
        {100.0, 0.0},
    };
    AdvMotion::SplinePoint points[splinePointCount]{};
    for (unsigned int point = 0; point < splinePointCount; ++point) {
        points[point].pos[0] = positions[point][0];
        points[point].pos[1] = positions[point][1];
    }

    result = advancedMotion.advMotion->StartCSplinePos(
        splineChannel, &spline, splinePointCount, points);
    if (result == 0) {
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeSplineResult =
        advancedMotion.advMotion->FreeSplineBuffer(splineChannel);
    if (result != 0) {
        return result;
    }
    if (freeSplineResult != 0) {
        return freeSplineResult;
    }

    for (int cycle = 0; cycle < 5 && result == 0; ++cycle) {
        result = io.SetOutBit(3, 1, 1);
        if (result == 0) {
            std::this_thread::sleep_for(std::chrono::milliseconds(200));
            result = io.SetOutBit(3, 1, 0);
            if (result == 0) {
                result = WaitForTask110LowOutput(io, coreMotion, 3, 1);
            }
        }
    }

    const int resetOutputResult = io.SetOutBit(3, 1, 0);
    if (result != 0) {
        return result;
    }
    if (resetOutputResult != 0) {
        return resetOutputResult;
    }
    return WaitForTask110LowOutput(io, coreMotion, 3, 1);
}
