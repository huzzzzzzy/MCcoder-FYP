
// Write C++ code to Start a relative position linear interpolation motion command of Axis 0 and 1 with  (200, -150) distance with 1000 velocity.
// Axes = [0, 1]

Motion::LinearIntplCommand lin{};
lin.axisCount = 2;
lin.axis[0] = 0;
lin.axis[1] = 1;
lin.target[0] = 200;
lin.target[1] = -150;
lin.profile.type = ProfileType::Trapezoidal;
lin.profile.velocity = 1000;
lin.profile.acc = 10000;
lin.profile.dec = 10000;

int ret = Wmx3Lib_cm.motion->StartLinearIntplMov(&lin);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartLinearIntplMov error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
    return;
}
