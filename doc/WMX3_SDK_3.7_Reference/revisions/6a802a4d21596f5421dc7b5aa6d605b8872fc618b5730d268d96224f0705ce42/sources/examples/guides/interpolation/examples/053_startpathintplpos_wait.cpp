
// Write C++ code to Start an absolute position path interpolation motion command of Axis 0 and 1 with velocity 1000. The 1st segment is a linear interpolation to position (-200, -200), the 2nd segment is a counterclockwise circular interpolation to position (-150, -200) with center point (0, 0), the 3rd segment is a linear interpolation to position (-180, -10), and the 4th segment is a clockwise circular interpolation to position (-10, -150) with center point (0, 0).
// clockwise: If 0, the arc will rotate in the counterclockwise direction. If 1, the arc will rotate in the clockwise direction.
// Axes = [0, 1]

AdvancedMotion adv(&Wmx3Lib);
AdvMotion::PathIntplCommand path{};
path.axis[0] = 0;
path.axis[1] = 1;
path.enableConstProfile = 1;
path.numPoints = 4;

Profile pathProfile{};
pathProfile.type = ProfileType::Trapezoidal;
pathProfile.velocity = 1000;
pathProfile.acc = 10000;
pathProfile.dec = 10000;
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.profile[i] = pathProfile;
}

path.type[0] = AdvMotion::PathIntplSegmentType::Linear;
path.type[1] = AdvMotion::PathIntplSegmentType::Circular;
path.type[2] = AdvMotion::PathIntplSegmentType::Linear;
path.type[3] = AdvMotion::PathIntplSegmentType::Circular;

path.target[0][0] = -200;
path.target[1][0] = -200;
path.target[0][1] = -150;
path.target[1][1] = -200;
path.target[0][2] = -180;
path.target[1][2] = -10;
path.target[0][3] = -10;
path.target[1][3] = -150;

path.centerPos[0][1] = 0;
path.centerPos[1][1] = 0;
path.centerPos[0][3] = 0;
path.centerPos[1][3] = 0;
// Native C++ uses +1 for counterclockwise and -1 for clockwise.
path.direction[1] = 1;
path.direction[3] = -1;

int ret = adv.advMotion->StartPathIntplPos(&path);
if (ret != 0) {
    char errorString[256]{};
    adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPathIntplPos error code is %d: %s\n", ret, errorString);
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
