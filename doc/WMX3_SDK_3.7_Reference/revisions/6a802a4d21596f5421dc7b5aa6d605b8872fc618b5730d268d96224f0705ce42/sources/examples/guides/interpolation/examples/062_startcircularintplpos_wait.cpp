
// Write C++ code to Start a clockwise circular interpolation motion command of Axis 0 and 1 with center position (100, 200), arc length 360, and velocity 1000.
// Axes = [0, 1]

Motion::CenterAndLengthCircularIntplCommand circularCommand{};
circularCommand.axis[0] = 0;
circularCommand.axis[1] = 1;
circularCommand.centerPos[0] = 100;
circularCommand.centerPos[1] = 200;
circularCommand.clockwise = 1;
circularCommand.arcLengthDegree = 360;
circularCommand.profile.type = ProfileType::Trapezoidal;
circularCommand.profile.velocity = 1000;
circularCommand.profile.acc = 10000;
circularCommand.profile.dec = 10000;

int ret = Wmx3Lib_cm.motion->StartCircularIntplPos(&circularCommand);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartCircularIntplPos error code is %d: %s\n", ret, errorString);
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
