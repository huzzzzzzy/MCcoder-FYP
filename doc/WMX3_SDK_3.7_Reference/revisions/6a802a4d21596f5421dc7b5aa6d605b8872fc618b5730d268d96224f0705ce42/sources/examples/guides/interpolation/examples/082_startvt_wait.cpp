
// Write C++ code to Execute a VT (Velocity-Time) command of Axis 0 of 6 points: (0,0),(100,500),(200,1000),(300,1500),(400,2000),(500,2500)
// Axes = [0]

Motion::VTCommand vt{};
vt.axis = 0;
vt.pointCount = 6;
const double pointData[6][2] = {
    {0, 0}, {100, 500}, {200, 1000},
    {300, 1500}, {400, 2000}, {500, 2500},
};
for (unsigned int i = 0; i < vt.pointCount; ++i) {
    vt.points[i].velocity = pointData[i][0];
    vt.points[i].timeMilliseconds = pointData[i][1];
}

int ret = Wmx3Lib_cm.motion->StartVT(&vt);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartVT error code is %d: %s\n", ret, errorString);
    return;
}
ret = Wmx3Lib_cm.motion->Wait(0);
if (ret != 0) {
    return;
}
