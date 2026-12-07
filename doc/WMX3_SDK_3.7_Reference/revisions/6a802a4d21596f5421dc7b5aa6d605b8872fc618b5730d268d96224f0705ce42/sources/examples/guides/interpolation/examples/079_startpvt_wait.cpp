
// Write C++ code to Execute a simple PVT command of Axis 0 consisting of five points as a format of (Position, Velocity, Time): (0,0,0),(55,1000,100),(205,2000,200),(450,3000,300),(600,0,400)
// Axes = [0]

Motion::PVTCommand pvt{};
pvt.axis = 0;
pvt.pointCount = 5;
const double pointData[5][3] = {
    {0, 0, 0},
    {55, 1000, 100},
    {205, 2000, 200},
    {450, 3000, 300},
    {600, 0, 400},
};
for (unsigned int i = 0; i < pvt.pointCount; ++i) {
    pvt.points[i].pos = pointData[i][0];
    pvt.points[i].velocity = pointData[i][1];
    pvt.points[i].timeMilliseconds = pointData[i][2];
}

int ret = Wmx3Lib_cm.motion->StartPVT(&pvt);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPVT error code is %d: %s\n", ret, errorString);
    return;
}
ret = Wmx3Lib_cm.motion->Wait(0);
if (ret != 0) {
    return;
}
