
// Write C++ code to Start a cubic spline motion command of Axis 2 and 3 with the total time of 1000ms to complete, the 1st point to 9th point are (0,0),(10,0),(50,50),(100,100),(100,150),(0,150),(0,100),(50,50),(7,8).
// Axes = [2, 3]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
int ret = Wmx3Lib_adv.advMotion->CreateSplineBuffer(0, 100);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("CreateSplineBuffer error code is %d: %s\n", ret, errorString);
    return;
}

AdvMotion::TotalTimeSplineCommand splineCommand{};
splineCommand.dimensionCount = 2;
splineCommand.axis[0] = 2;
splineCommand.axis[1] = 3;
splineCommand.totalTimeMilliseconds = 1000;

AdvMotion::SplinePoint splinePoint[9]{};
const double splinePositions[9][2] = {
    {0, 0}, {10, 0}, {50, 50}, {100, 100}, {100, 150},
    {0, 150}, {0, 100}, {50, 50}, {7, 8}
};
for (unsigned int i = 0; i < 9; ++i) {
    splinePoint[i].pos[0] = splinePositions[i][0];
    splinePoint[i].pos[1] = splinePositions[i][1];
}

ret = Wmx3Lib_adv.advMotion->StartCSplinePos(0, &splineCommand, 9, splinePoint);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartCSplinePos error code is %d: %s\n", ret, errorString);
    Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 2;
axisSel.axis[1] = 3;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
int freeRet = Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
if (ret != 0 || freeRet != 0) {
    const int reportRet = ret != 0 ? ret : freeRet;
    char errorString[256]{};
    if (ret != 0) {
        Wmx3Lib_cm.ErrorToString(reportRet, errorString, sizeof(errorString));
    } else {
        Wmx3Lib_adv.ErrorToString(reportRet, errorString, sizeof(errorString));
    }
    std::printf("%s error code is %d: %s\n", ret != 0 ? "Wait" : "FreeSplineBuffer", reportRet, errorString);
    return;
}
