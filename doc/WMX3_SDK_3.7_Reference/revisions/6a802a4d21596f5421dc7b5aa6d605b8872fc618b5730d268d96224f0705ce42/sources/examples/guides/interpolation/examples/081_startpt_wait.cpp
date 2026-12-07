
// Write C++ code to Execute a PT (Position-Time) command of Axis 0 of 6 points: (0,0),(100,500),(160,1000),(200,1500),(260,2000),(300,2500)
// Axes = [0]

Motion::PTCommand pt{};
pt.axis = 0;
pt.pointCount = 6;
const double pointData[6][2] = {
    {0, 0}, {100, 500}, {160, 1000},
    {200, 1500}, {260, 2000}, {300, 2500},
};
for (unsigned int i = 0; i < pt.pointCount; ++i) {
    pt.points[i].pos = pointData[i][0];
    pt.points[i].timeMilliseconds = pointData[i][1];
}

int ret = Wmx3Lib_cm.motion->StartPT(&pt);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPT error code is %d: %s\n", ret, errorString);
    return;
}
ret = Wmx3Lib_cm.motion->Wait(0);
if (ret != 0) {
    return;
}
