
// Write C++ code to Start a helical interpolation motion command of clockwise circular interpolation of Axis 4 and 5 with center position  (100, 120), rotation degree 720, and velocity 1060, while concurrently moving axis 8 as the linear axis to position 140.
// Axes = [4, 5, 8]

Motion::HelicalIntplCommand helicalCommand{};
helicalCommand.axis[0] = 4;
helicalCommand.axis[1] = 5;
helicalCommand.zAxis = 8;
helicalCommand.centerPos[0] = 100;
helicalCommand.centerPos[1] = 120;
helicalCommand.zEndPos = 140;
helicalCommand.clockwise = 1;
helicalCommand.arcLengthDegree = 720;
helicalCommand.profile.type = ProfileType::Trapezoidal;
helicalCommand.profile.velocity = 1060;
helicalCommand.profile.acc = 10000;
helicalCommand.profile.dec = 10000;

int ret = Wmx3Lib_cm.motion->StartHelicalIntplPos(&helicalCommand);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartHelicalIntplPos error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 3;
axisSel.axis[0] = 4;
axisSel.axis[1] = 5;
axisSel.axis[2] = 8;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
    return;
}
