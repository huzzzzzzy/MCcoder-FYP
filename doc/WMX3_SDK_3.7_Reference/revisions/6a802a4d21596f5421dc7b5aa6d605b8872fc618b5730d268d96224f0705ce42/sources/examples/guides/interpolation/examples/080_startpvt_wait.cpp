
// Write C++ code to Execute a PVT interpolation command of Axis 0 and Axis 1 of 4 points as a format of (Position0, Velocity0, Time0, Position1, Velocity1, Time1): (0,0,0,0,0,0),(50,1000,100,100,2000,100),(100,2000,200,250,1000,200),(200,0,300,300,0,300)
// Axes = [0, 1]

Motion::PVTIntplCommand pvt{};
pvt.axisCount = 2;
pvt.axis[0] = 0;
pvt.axis[1] = 1;
pvt.pointCount[0] = 4;
pvt.pointCount[1] = 4;
const double pointData[2][4][3] = {
    {{0, 0, 0}, {50, 1000, 100}, {100, 2000, 200}, {200, 0, 300}},
    {{0, 0, 0}, {100, 2000, 100}, {250, 1000, 200}, {300, 0, 300}},
};
for (unsigned int axisIndex = 0; axisIndex < pvt.axisCount; ++axisIndex) {
    for (unsigned int pointIndex = 0; pointIndex < pvt.pointCount[axisIndex]; ++pointIndex) {
        pvt.points[axisIndex][pointIndex].pos = pointData[axisIndex][pointIndex][0];
        pvt.points[axisIndex][pointIndex].velocity = pointData[axisIndex][pointIndex][1];
        pvt.points[axisIndex][pointIndex].timeMilliseconds = pointData[axisIndex][pointIndex][2];
    }
}

int ret = Wmx3Lib_cm.motion->StartPVT(&pvt);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPVT interpolation error code is %d: %s\n", ret, errorString);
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
