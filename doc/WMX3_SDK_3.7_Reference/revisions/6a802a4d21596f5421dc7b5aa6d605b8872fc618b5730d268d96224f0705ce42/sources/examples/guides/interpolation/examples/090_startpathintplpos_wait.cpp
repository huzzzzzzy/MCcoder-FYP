
// Write C++ code to Execute an absolute position path interpolation motion command of Axis 0 and 1 with auto smoothing and the velocity is 1000. The 1st segment is a linear interpolation to position (40, 100) with autoSmoothRadius 10, and the 2nd segment is a linear interpolation to position (80, 0) with autoSmoothRadius 20, and the 3rd segment is a linear interpolation to position (120, 100) with autoSmoothRadius 30, and the 4th segment is a linear interpolation to position (160, 0) with autoSmoothRadius 40, and the 5th segment is a linear interpolation to position (200, 100) with autoSmoothRadius 50, and the 6th segment is a linear interpolation to position (240, 0).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
AdvMotion::PathIntplCommand path{};
path.axis[0] = 0;
path.axis[1] = 1;
path.enableConstProfile = 1;
path.enableAutoSmooth = 1;
path.numPoints = 6;
path.profile[0].type = ProfileType::Trapezoidal;
path.profile[0].velocity = 1000;
path.profile[0].acc = 10000;
path.profile[0].dec = 10000;

const double targets[2][6] = {
    {40, 80, 120, 160, 200, 240},
    {100, 0, 100, 0, 100, 0},
};
const double radii[6] = {10, 20, 30, 40, 50, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.type[i] = AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][i] = targets[0][i];
    path.target[1][i] = targets[1][i];
    path.autoSmoothRadius[i] = radii[i];
}

int ret = Wmx3Lib_adv.advMotion->StartPathIntplPos(&path);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    return;
}
