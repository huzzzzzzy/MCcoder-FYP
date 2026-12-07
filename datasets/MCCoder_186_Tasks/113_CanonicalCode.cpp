#include "AdvancedMotionApi.h"
#include "CoreMotionApi.h"

#include <cmath>
#include <chrono>
#include <thread>

using namespace wmx3Api;

// NOTE: This file is a task-specific WMX3 code fragment, not a standalone
// executable. Assemble it with the shared Program.cpp template before building.

// Completed task specification: Use a Trapezoidal motion profile. Apply 10000
// axis units per second squared during both acceleration and deceleration.
// Start the motion from rest and finish at zero velocity. For the look-ahead
// path, use composite acceleration 10000, sample distance 100, and stop when
// the path buffer is empty. For the Axis 3 synchronous moves, use a
// Trapezoidal profile with equal acceleration and deceleration of 10000 and
// zero boundary velocities. For the PVT circle, generate twenty equally
// spaced unique points counterclockwise, beginning at (0, 0), at times from 0
// through 1900 milliseconds in 100-millisecond steps.

// Look-ahead, spline, and master/slave resources are released on every
// applicable exit path. Returns 0 on success or a native WMX3 error code.

int RunCanonicalTask113(AdvancedMotion& advancedMotion,
                        CoreMotion& coreMotion) {
    constexpr int lookaheadChannel = 10;
    int result = advancedMotion.advMotion->CreatePathIntplLookaheadBuffer(
        lookaheadChannel, 1000);
    if (result != 0) {
        return result;
    }

    AdvMotion::PathIntplLookaheadConfiguration configuration{};
    configuration.axisCount = 2;
    configuration.axis[0] = 3;
    configuration.axis[1] = 5;
    configuration.compositeVel = 1500.0;
    configuration.compositeAcc = 10000.0;
    configuration.sampleDistance = 100.0;
    configuration.stopOnEmptyBuffer = true;
    result = advancedMotion.advMotion->SetPathIntplLookaheadConfiguration(
        lookaheadChannel, &configuration);

    constexpr unsigned int pathPointCount = 4U;
    constexpr double pathTargets[pathPointCount][2] = {
        {50.0, 0.0},
        {50.0, 50.0},
        {0.0, 50.0},
        {0.0, 0.0},
    };
    AdvMotion::PathIntplLookaheadCommand path{};
    path.numPoints = pathPointCount;
    for (unsigned int point = 0; point < pathPointCount; ++point) {
        path.point[point].type =
            AdvMotion::PathIntplLookaheadSegmentType::Linear;
        path.point[point].data.linear.axisCount = 2;
        path.point[point].data.linear.axis[0] = 3;
        path.point[point].data.linear.axis[1] = 5;
        path.point[point].data.linear.target[0] = pathTargets[point][0];
        path.point[point].data.linear.target[1] = pathTargets[point][1];
        path.point[point].data.linear.smoothRadius =
            point + 1U < pathPointCount ? 12.0 : 0.0;
    }
    if (result == 0) {
        result = advancedMotion.advMotion->AddPathIntplLookaheadCommand(
            lookaheadChannel, &path);
    }
    if (result == 0) {
        result = advancedMotion.advMotion->StartPathIntplLookahead(
            lookaheadChannel);
    }
    if (result == 0) {
        AxisSelection axes{};
        axes.axisCount = 2;
        axes.axis[0] = 3;
        axes.axis[1] = 5;
        result = coreMotion.motion->Wait(&axes);
    }
    const int freeLookaheadResult =
        advancedMotion.advMotion->FreePathIntplLookaheadBuffer(
            lookaheadChannel);
    if (result != 0) {
        return result;
    }
    if (freeLookaheadResult != 0) {
        return freeLookaheadResult;
    }

    constexpr int splineChannel = 0;
    result = advancedMotion.advMotion->CreateSplineBuffer(
        splineChannel, 100);
    if (result != 0) {
        return result;
    }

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
    AdvMotion::TotalTimeSplineCommand spline{};
    spline.dimensionCount = 2;
    spline.axis[0] = 3;
    spline.axis[1] = 5;
    spline.totalTimeMilliseconds = 1000.0;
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
        axes.axis[0] = 3;
        axes.axis[1] = 5;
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

    result = coreMotion.sync->SetSyncMasterSlave(3, 5);
    if (result != 0) {
        return result;
    }

    Motion::PosCommand masterMove{};
    masterMove.axis = 3;
    masterMove.profile.type = ProfileType::Trapezoidal;
    masterMove.profile.velocity = 1000.0;
    masterMove.profile.acc = 10000.0;
    masterMove.profile.dec = 10000.0;
    masterMove.profile.startingVelocity = 0.0;
    masterMove.profile.endVelocity = 0.0;
    constexpr double masterTargets[2] = {120.0, 240.0};
    for (const double target : masterTargets) {
        if (result == 0) {
            masterMove.target = target;
            result = coreMotion.motion->StartPos(&masterMove);
        }
        if (result == 0) {
            result = coreMotion.motion->Wait(masterMove.axis);
        }
    }
    const int resolveSyncResult = coreMotion.sync->ResolveSync(5);
    if (result != 0) {
        return result;
    }
    if (resolveSyncResult != 0) {
        return resolveSyncResult;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(10));

    constexpr unsigned int circlePointCount = 20U;
    constexpr double pi = 3.14159265358979323846;
    Motion::PVTIntplCommand pvt{};
    pvt.axisCount = 2;
    pvt.axis[0] = 3;
    pvt.axis[1] = 5;
    pvt.pointCount[0] = circlePointCount;
    pvt.pointCount[1] = circlePointCount;
    for (unsigned int point = 0; point < circlePointCount; ++point) {
        const double index = static_cast<double>(point);
        const double angle = 2.0 * pi * index /
                             static_cast<double>(circlePointCount);
        // The first point is at 0 ms; each following point is 100 ms later,
        // matching the dataset convention for this same circle PVT task.
        const double timeMilliseconds = index * 100.0;
        pvt.points[0][point].pos = -50.0 + 50.0 * std::cos(angle);
        pvt.points[0][point].velocity = 100.0;
        pvt.points[0][point].timeMilliseconds = timeMilliseconds;
        pvt.points[1][point].pos = 50.0 * std::sin(angle);
        pvt.points[1][point].velocity = 100.0;
        pvt.points[1][point].timeMilliseconds = timeMilliseconds;
    }

    constexpr int axisStillSyncSlave = 65553;
    for (unsigned int retry = 0; retry < 20U; ++retry) {
        result = coreMotion.motion->StartPVT(&pvt);
        if (result != axisStillSyncSlave) {
            break;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    if (result != 0) {
        return result;
    }
    AxisSelection pvtAxes{};
    pvtAxes.axisCount = 2;
    pvtAxes.axis[0] = 3;
    pvtAxes.axis[1] = 5;
    return coreMotion.motion->Wait(&pvtAxes);
}
