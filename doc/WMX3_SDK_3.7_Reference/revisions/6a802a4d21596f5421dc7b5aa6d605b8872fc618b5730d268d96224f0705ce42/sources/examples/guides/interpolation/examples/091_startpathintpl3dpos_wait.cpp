
// Write C++ code to Execute a 3D path interpolation of Axis 0, 1, and 2 with velocity 200. There are 21 segments. 1)Linear interpolation to (90,0,0); 2)Circular interpolation to (100,10,0) with center (97.071,10-7.071,0); 3)Linear interpolation to (100,90,0); 4)Circular interpolation to (90,100,0) with center (97.071,97.071,0); 5)Linear interpolation to (10,100,0); 6)Circular interpolation to (0,90,0) with center (10-7.071,97.071,0); 7)Linear interpolation to (0,0,0); 8)Linear interpolation to (90,0,0); 9)Circular interpolation to (100,0,-10) with center (97.071,0,-10+7.071); 10)Linear interpolation to (100,0,-90); 11)Circular interpolation to (90,0,-100) with center (97.071,0,-97.071); 12)Linear interpolation to (10,0,-100); 13)Circular interpolation to (0,0,-90) with center (10-7.071,0,-97.071); 14)Linear interpolation to (0,0,0); 15)Linear interpolation to (0,90,0);  16)Circular interpolation to (0,100,-10) with center (0,97.071,-10+7.071); 17)Linear interpolation to (0,100,-90); 18)Circular interpolation to (0,90,-100) with center (0,97.071,-97.071); 19)Linear interpolation to (0,10,-100); 20)Circular interpolation to (0,0,-90) with center (0,10-7.071,-97.071); 21)Linear interpolation to (0,0,0).
// Axes = [0, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
AdvMotion::PathIntpl3DCommand path{};
path.axis[0] = 0;
path.axis[1] = 1;
path.axis[2] = 2;
path.enableConstProfile = 1;
path.numPoints = 21;
path.profile[0].type = ProfileType::Trapezoidal;
path.profile[0].velocity = 200;
path.profile[0].acc = 2000;
path.profile[0].dec = 2000;

const double targets[3][21] = {
    {90,100,100,90,10,0,0,90,100,100,90,10,0,0,0,0,0,0,0,0,0},
    {0,10,90,100,100,90,0,0,0,0,0,0,0,0,90,100,100,90,10,0,0},
    {0,0,0,0,0,0,0,0,-10,-90,-100,-100,-90,0,0,-10,-90,-100,-100,-90,0},
};
const double intermediate[3][21] = {
    {0,97.071,0,97.071,0,2.929,0,0,97.071,0,97.071,0,2.929,0,0,0,0,0,0,0,0},
    {0,2.929,0,97.071,0,97.071,0,0,0,0,0,0,0,0,0,97.071,0,97.071,0,2.929,0},
    {0,0,0,0,0,0,0,0,-2.929,0,-97.071,0,-97.071,0,0,-2.929,0,-97.071,0,-97.071,0},
};
const bool circular[21] = {
    false,true,false,true,false,true,false,false,true,false,true,
    false,true,false,false,true,false,true,false,true,false,
};
for (unsigned int point = 0; point < path.numPoints; ++point) {
    path.type[point] = circular[point]
        ? AdvMotion::PathIntplSegmentType::Circular
        : AdvMotion::PathIntplSegmentType::Linear;
    for (unsigned int dimension = 0; dimension < 3; ++dimension) {
        path.target[dimension][point] = targets[dimension][point];
        if (circular[point]) {
            path.circleIntermediateTarget[dimension][point] = intermediate[dimension][point];
        }
    }
}

int ret = Wmx3Lib_adv.advMotion->StartPathIntpl3DPos(&path);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPathIntpl3DPos error code is %d: %s\n", ret, errorString);
    return;
}
AxisSelection axisSel{};
axisSel.axisCount = 3;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
axisSel.axis[2] = 2;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    return;
}
