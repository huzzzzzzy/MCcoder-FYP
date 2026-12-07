#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. The
// acceleration and deceleration are both 10000 axis units per second squared.
// Start the motion from rest and finish at zero velocity.

// PVT and spline buffers are explicitly allocated and released on every
// post-creation path. Returns 0 on success, otherwise a native WMX3 error
// code.

int RunCanonicalTask166(AdvancedMotion& advancedMotion,
                        CoreMotion& coreMotion) {
    constexpr unsigned int pvtPointCount = 6U;
    constexpr double pvtPointData[pvtPointCount][3] = {
        {0.0, 0.0, 0.0},
        {50.0, 1000.0, 100.0},
        {100.0, 2000.0, 200.0},
        {200.0, 3000.0, 300.0},
        {300.0, 1000.0, 400.0},
        {200.0, 0.0, 500.0},
    };

    Motion::PVTCommand pvt{};
    pvt.axis = 1;
    pvt.pointCount = pvtPointCount;
    for (unsigned int point = 0; point < pvtPointCount; ++point) {
        pvt.points[point].pos = pvtPointData[point][0];
        pvt.points[point].velocity = pvtPointData[point][1];
        pvt.points[point].timeMilliseconds = pvtPointData[point][2];
    }

    // A prior interrupted run may have left this per-axis buffer allocated.
    // Free it best-effort, then allow the controller to apply the change.
    coreMotion.motion->FreePVTBuffer(pvt.axis);
    std::this_thread::sleep_for(std::chrono::milliseconds(10));

    int result = coreMotion.motion->CreatePVTBuffer(
        pvt.axis, pvtPointCount);
    if (result != 0) {
        return result;
    }

    result = coreMotion.motion->StartPVT(&pvt);
    if (result == 0) {
        result = coreMotion.motion->Wait(pvt.axis);
    }

    const int freePvtResult =
        coreMotion.motion->FreePVTBuffer(pvt.axis);
    if (result != 0) {
        return result;
    }
    if (freePvtResult != 0) {
        return freePvtResult;
    }

    Motion::LinearIntplCommand interpolation{};
    interpolation.axisCount = 2;
    interpolation.axis[0] = 1;
    interpolation.axis[1] = 3;
    interpolation.target[0] = 100.0;
    interpolation.target[1] = 100.0;
    interpolation.profile.type = ProfileType::Trapezoidal;
    interpolation.profile.velocity = 1000.0;
    interpolation.profile.acc = 10000.0;
    interpolation.profile.dec = 10000.0;
    interpolation.profile.startingVelocity = 0.0;
    interpolation.profile.endVelocity = 0.0;

    result = coreMotion.motion->StartLinearIntplPos(&interpolation);
    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 1;
        axes.axis[1] = 3;
        result = coreMotion.motion->Wait(&axes);
    }
    if (result != 0) {
        return result;
    }

    constexpr int splineChannel = 0;
    // Likewise, recover a spline channel retained by an interrupted run.
    advancedMotion.advMotion->FreeSplineBuffer(splineChannel);
    std::this_thread::sleep_for(std::chrono::milliseconds(10));

    result = advancedMotion.advMotion->CreateSplineBuffer(
        splineChannel, 100);
    if (result != 0) {
        return result;
    }

    AdvMotion::TotalTimeSplineCommand spline{};
    spline.dimensionCount = 2;
    spline.axis[0] = 8;
    spline.axis[1] = 9;
    spline.totalTimeMilliseconds = 1000.0;

    constexpr unsigned int splinePointCount = 9U;
    constexpr double splinePositions[splinePointCount][2] = {
        {0.0, 0.0},
        {10.0, 10.0},
        {-20.0, -20.0},
        {30.0, 30.0},
        {-40.0, -40.0},
        {50.0, 50.0},
        {-60.0, -60.0},
        {70.0, 70.0},
        {-80.0, -80.0},
    };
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
        axes.axis[0] = 8;
        axes.axis[1] = 9;
        result = coreMotion.motion->Wait(&axes);
    }

    const int freeResult =
        advancedMotion.advMotion->FreeSplineBuffer(splineChannel);
    return result != 0 ? result : freeResult;
}
