
// Write C++ code to Execute an absolute position linear interpolation motion command. Control Axis 0 and Axis 1 to linearly interpolate to position (300, 100). Set the maximum velocity of Axis 0 to 600 and Axis 1 to 500, with a maximum acceleration and deceleration of Axis 0 to 4000 and Axis 1 to 3000.
// Axes = [0, 1]

Motion::LinearIntplCommand lin{};
lin.axisCount = 2;
lin.axis[0] = 0;
lin.axis[1] = 1;
lin.target[0] = 300;
lin.target[1] = 100;
lin.maxVelocity[0] = 600;
lin.maxVelocity[1] = 500;
lin.maxAcc[0] = 4000;
lin.maxAcc[1] = 3000;
lin.maxDec[0] = 4000;
lin.maxDec[1] = 3000;
lin.profile.type = ProfileType::Trapezoidal;
lin.profile.velocity = 1000;
lin.profile.acc = 10000;
lin.profile.dec = 10000;
int ret = Wmx3Lib_cm.motion->StartLinearIntplPos(&lin);
if (ret != 0) {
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
