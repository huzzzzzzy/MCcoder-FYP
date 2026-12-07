
// Write C++ code to Execute a velocity and acceleration limited cubic spline of Axis 0 and Axis 1 with 9 points and the velocity limit of Axis 0 and Axis 1 is 400 and 300, and the acceleration limit of Axis 0 and Axis 1 is 4000 and 3000, and the composite velocity and acceleration is 1000 and 10000: (0,0),(100,0),(50,50),(100,100),(100,150),(0,150),(0,100),(50,50),(0,0).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreeSplineBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreateSplineBuffer(0, 200);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}
std::this_thread::sleep_for(std::chrono::milliseconds(1));

AdvMotion::VelAccLimitedSplineCommand spline{};
spline.dimensionCount = 2;
spline.axis[0] = 0;
spline.axis[1] = 1;
spline.velLimit[0] = 400;
spline.velLimit[1] = 300;
spline.accLimit[0] = 4000;
spline.accLimit[1] = 3000;
spline.compositeVel = 1000;
spline.compositeAcc = 10000;
spline.sampleMultiplier = 20;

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
    return;
}
std::this_thread::sleep_for(std::chrono::milliseconds(500));
