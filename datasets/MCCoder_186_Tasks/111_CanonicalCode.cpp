#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"
#include "CyclicBufferApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Use equal
// acceleration and deceleration values of 10000 axis units per second
// squared. Start the motion from rest and finish at zero velocity.

// The cyclic and spline buffers are released on every post-creation path.
// Returns 0 on success, -1 on cyclic-buffer timeout, or a WMX3 error code.

int RunCanonicalTask111(CyclicBuffer& cyclicBuffer,
                        AdvancedMotion& advancedMotion,
                        CoreMotion& coreMotion) {
    constexpr int cyclicAxis = 1;

    // Recover from an interrupted earlier run that left the buffer open.
    cyclicBuffer.CloseCyclicBuffer(cyclicAxis);
    std::this_thread::sleep_for(std::chrono::milliseconds(10));

    int result = cyclicBuffer.OpenCyclicBuffer(cyclicAxis, 1024);
    if (result != 0) {
        return result;
    }

    result = cyclicBuffer.Execute(cyclicAxis);
    CyclicBufferSingleAxisCommand cyclicCommand{};
    if (result == 0) {
        cyclicCommand.type = CyclicBufferCommandType::AbsolutePos;
        cyclicCommand.intervalCycles = 100;
        cyclicCommand.command = 60.0;
        result = cyclicBuffer.AddCommand(cyclicAxis, &cyclicCommand);
    }
    if (result == 0) {
        cyclicCommand.type = CyclicBufferCommandType::RelativePos;
        cyclicCommand.intervalCycles = 100;
        cyclicCommand.command = 140.0;
        result = cyclicBuffer.AddCommand(cyclicAxis, &cyclicCommand);
    }
    if (result == 0) {
        cyclicCommand.type = CyclicBufferCommandType::AbsolutePos;
        cyclicCommand.intervalCycles = 200;
        cyclicCommand.command = -100.0;
        result = cyclicBuffer.AddCommand(cyclicAxis, &cyclicCommand);
    }

    CyclicBufferSingleAxisStatus cyclicStatus{};
    bool cyclicComplete = false;
    for (unsigned int poll = 0; result == 0 && poll < 5000U; ++poll) {
        result = cyclicBuffer.GetStatus(cyclicAxis, &cyclicStatus);
        if (result != 0 || cyclicStatus.remainCount == 0) {
            cyclicComplete = result == 0;
            break;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    if (result == 0 && !cyclicComplete) {
        result = -1;
    }

    const int closeCyclicResult =
        cyclicBuffer.CloseCyclicBuffer(cyclicAxis);
    if (result != 0) {
        return result;
    }
    if (closeCyclicResult != 0) {
        return closeCyclicResult;
    }

    constexpr unsigned int pvtPointCount = 6U;
    constexpr double pvtData[pvtPointCount][3] = {
        {0.0, 0.0, 0.0},
        {50.0, 1000.0, 100.0},
        {100.0, 2000.0, 200.0},
        {200.0, 3000.0, 300.0},
        {300.0, 1000.0, 400.0},
        {200.0, 0.0, 500.0},
    };
    Motion::PVTCommand pvt{};
    pvt.axis = 2;
    pvt.pointCount = pvtPointCount;
    for (unsigned int point = 0; point < pvtPointCount; ++point) {
        pvt.points[point].pos = pvtData[point][0];
        pvt.points[point].velocity = pvtData[point][1];
        pvt.points[point].timeMilliseconds = pvtData[point][2];
    }
    result = coreMotion.motion->StartPVT(&pvt);
    if (result == 0) {
        result = coreMotion.motion->Wait(pvt.axis);
    }
    if (result != 0) {
        return result;
    }

    constexpr unsigned int timePointCount = 5U;
    constexpr double ptData[timePointCount][2] = {
        {50.0, 0.0},
        {-50.0, 100.0},
        {50.0, 200.0},
        {-50.0, 300.0},
        {0.0, 400.0},
    };
    Motion::PTCommand pt{};
    pt.axis = 3;
    pt.pointCount = timePointCount;
    for (unsigned int point = 0; point < timePointCount; ++point) {
        pt.points[point].pos = ptData[point][0];
        pt.points[point].timeMilliseconds = ptData[point][1];
    }
    result = coreMotion.motion->StartPT(&pt);
    if (result == 0) {
        result = coreMotion.motion->Wait(pt.axis);
    }
    if (result != 0) {
        return result;
    }

    constexpr double vtData[timePointCount][2] = {
        {60.0, 0.0},
        {-60.0, 100.0},
        {60.0, 200.0},
        {-60.0, 300.0},
        {0.0, 400.0},
    };
    Motion::VTCommand vt{};
    vt.axis = 4;
    vt.pointCount = timePointCount;
    for (unsigned int point = 0; point < timePointCount; ++point) {
        vt.points[point].velocity = vtData[point][0];
        vt.points[point].timeMilliseconds = vtData[point][1];
    }
    result = coreMotion.motion->StartVT(&vt);
    if (result == 0) {
        result = coreMotion.motion->Wait(vt.axis);
    }
    if (result != 0) {
        return result;
    }

    Motion::PosCommand relativeMove{};
    relativeMove.axis = 5;
    relativeMove.target = 60.0;
    relativeMove.profile.type = ProfileType::Trapezoidal;
    relativeMove.profile.velocity = 1400.0;
    relativeMove.profile.acc = 10000.0;
    relativeMove.profile.dec = 10000.0;
    relativeMove.profile.startingVelocity = 0.0;
    relativeMove.profile.endVelocity = 0.0;
    result = coreMotion.motion->StartMov(&relativeMove);
    if (result == 0) {
        result = coreMotion.motion->Wait(relativeMove.axis);
    }
    if (result != 0) {
        return result;
    }

    constexpr int splineChannel = 0;
    constexpr unsigned int splinePointCount = 5U;
    constexpr double splinePositions[splinePointCount][2] = {
        {0.0, 0.0},
        {25.0, 50.0},
        {50.0, 0.0},
        {75.0, -50.0},
        {100.0, 0.0},
    };
    result = advancedMotion.advMotion->CreateSplineBuffer(
        splineChannel, 100);
    if (result != 0) {
        return result;
    }

    AdvMotion::TotalTimeSplineCommand spline{};
    spline.dimensionCount = 2;
    spline.axis[0] = 5;
    spline.axis[1] = 6;
    spline.totalTimeMilliseconds = 1500.0;
    AdvMotion::SplinePoint splinePoints[splinePointCount]{};
    for (unsigned int point = 0; point < splinePointCount; ++point) {
        splinePoints[point].pos[0] = splinePositions[point][0];
        splinePoints[point].pos[1] = splinePositions[point][1];
    }

    result = advancedMotion.advMotion->StartCSplinePos(
        splineChannel, &spline, splinePointCount, splinePoints);
    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 5;
        axes.axis[1] = 6;
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeSplineResult =
        advancedMotion.advMotion->FreeSplineBuffer(splineChannel);
    return result != 0 ? result : freeSplineResult;
}
