
// Write C++ code to Execute an absolute position path interpolation motion command of Axis 0 and 1 with velocity 1000. The 1st segment is a linear interpolation to position (100, 0), the 2nd segment is a clockwise circular interpolation to position (150, 50) with center point (100, 50), the 3rd segment is a linear interpolation to position (150, 100), the 4th segment is a clockwise circular interpolation to position (100, 150) with center point (100, 100), the 5th segment is a linear interpolation to position (0, 150), the 6th segment is a clockwise circular interpolation to position (-50, 100) with center point (0, 100), the 7th segment is a linear interpolation to position (-50, 50), the 8th segment is a clockwise circular interpolation to position (0, 0) with center point (0, 50).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
AdvMotion::PathIntplCommand path{};
path.axis[0] = 0;
path.axis[1] = 1;
path.enableConstProfile = 1;
path.numPoints = 8;
path.profile[0].type = ProfileType::Trapezoidal;
path.profile[0].velocity = 1000;
path.profile[0].acc = 10000;
path.profile[0].dec = 10000;

const double targets[2][8] = {
    {100, 150, 150, 100, 0, -50, -50, 0},
    {0, 50, 100, 150, 150, 100, 50, 0},
};
const double centers[2][8] = {
    {0, 100, 0, 100, 0, 0, 0, 0},
    {0, 50, 0, 100, 0, 100, 0, 50},
};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    const bool circular = (i % 2) == 1;
    path.type[i] = circular
        ? AdvMotion::PathIntplSegmentType::Circular
        : AdvMotion::PathIntplSegmentType::Linear;
    path.target[0][i] = targets[0][i];
    path.target[1][i] = targets[1][i];
    if (circular) {
        path.centerPos[0][i] = centers[0][i];
        path.centerPos[1][i] = centers[1][i];
        path.direction[i] = -1;  // Native C++: -1 is clockwise.
    }
}

int ret = Wmx3Lib_adv.advMotion->StartPathIntplPos(&path);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPathIntplPos error code is %d: %s\n", ret, errorString);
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
