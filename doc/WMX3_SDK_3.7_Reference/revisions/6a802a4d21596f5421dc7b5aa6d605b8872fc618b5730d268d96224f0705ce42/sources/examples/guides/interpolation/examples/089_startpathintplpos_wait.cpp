
// Write C++ code to Execute an absolute position path interpolation motion command of Axis 0 and 1 specifying the Motion Profile for Each Segment. The 1st segment is a linear interpolation to position (100, 0) with velocity and endvelocity 1000, the 2nd segment is a clockwise circular interpolation to position (150, 50) with center point (100, 50) with velocity and endvelocity 900, the 3rd segment is a linear interpolation to position (150, 100) with velocity and endvelocity 800, the 4th segment is a clockwise circular interpolation to position (100, 150) with center point (100, 100) with velocity and endvelocity 700, the 5th segment is a linear interpolation to position (0, 150) with velocity and endvelocity 600, the 6th segment is a clockwise circular interpolation to position (-50, 100) with center point (0, 100) with velocity and endvelocity 700, the 7th segment is a linear interpolation to position (-50, 50) with velocity and endvelocity 800, the 8th segment is a clockwise circular interpolation to position (0, 0) with center point (0, 50) with velocity 900. 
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
path.enableConstProfile = 0;
path.numPoints = 8;

const double targets[2][8] = {
    {100, 150, 150, 100, 0, -50, -50, 0},
    {0, 50, 100, 150, 150, 100, 50, 0},
};
const double centers[2][8] = {
    {0, 100, 0, 100, 0, 0, 0, 0},
    {0, 50, 0, 100, 0, 100, 0, 50},
};
const double velocities[8] = {1000, 900, 800, 700, 600, 700, 800, 900};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    const bool circular = (i % 2) == 1;
    path.type[i] = circular
        ? AdvMotion::PathIntplSegmentType::Circular
        : AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][i] = targets[0][i];
    path.target[1][i] = targets[1][i];
    path.profile[i].type = ProfileType::Trapezoidal;
    path.profile[i].velocity = velocities[i];
    path.profile[i].acc = 10000;
    path.profile[i].dec = 10000;
    if (i + 1 < path.numPoints) {
        path.profile[i].endVelocity = velocities[i];
    }
    if (circular) {
        path.centerPos[0][i] = centers[0][i];
        path.centerPos[1][i] = centers[1][i];
        path.direction[i] = -1;
    }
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
