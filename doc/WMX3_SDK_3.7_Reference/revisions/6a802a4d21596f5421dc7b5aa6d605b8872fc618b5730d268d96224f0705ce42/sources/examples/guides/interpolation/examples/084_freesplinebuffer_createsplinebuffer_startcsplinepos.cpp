
// Write C++ code to Execute a total time(1s) type cubic spline of Axis 0 and Axis 1 with 9 points: (0,0),(100,0),(50,50),(100,100),(100,150),(0,150),(0,100),(50,50),(0,0).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreateSplineBuffer(0, 100);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("CreateSplineBuffer error code is %d: %s\n", ret, errorString);
    return;
}

AdvMotion::TotalTimeSplineCommand spline{};
spline.dimensionCount = 2;
spline.axis[0] = 0;
spline.axis[1] = 1;
spline.totalTimeMilliseconds = 1000;

AdvMotion::SplinePoint points[9]{};
const double positions[9][2] = {
    {0, 0}, {100, 0}, {50, 50}, {100, 100}, {100, 150},
    {0, 150}, {0, 100}, {50, 50}, {0, 0},
};
for (unsigned int i = 0; i < 9; ++i) {
    points[i].pos[0] = positions[i][0];
    points[i].pos[1] = positions[i][1];
}

ret = Wmx3Lib_adv.advMotion->StartCSplinePos(0, &spline, 9, points);
if (ret == 0) {
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 0;
    axisSel.axis[1] = 1;
    ret = Wmx3Lib_cm.motion->Wait(&axisSel);
}
const int freeRet = Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
if (ret != 0 || freeRet != 0) {
    const int reportRet = ret != 0 ? ret : freeRet;
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(reportRet, errorString, sizeof(errorString));
    std::printf("Spline error code is %d: %s\n", reportRet, errorString);
    return;
}
std::this_thread::sleep_for(std::chrono::milliseconds(500));
