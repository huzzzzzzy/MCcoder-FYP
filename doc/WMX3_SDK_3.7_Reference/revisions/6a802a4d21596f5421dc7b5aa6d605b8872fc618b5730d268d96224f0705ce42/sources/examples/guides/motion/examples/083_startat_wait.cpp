
// Write C++ code to Execute anw AT (Acceleration-Time) command of Axis 0 of 7 points: (0,0),(100,500),(100,1000),(-100,1500),(100,2000),(-100,2500),(-100,3000)
// Axes = [0]

Motion::ATCommand at{};
at.axis = 0;
at.pointCount = 7;
const double pointData[7][2] = {
    {0, 0}, {100, 500}, {100, 1000}, {-100, 1500},
    {100, 2000}, {-100, 2500}, {-100, 3000},
};
for (unsigned int i = 0; i < at.pointCount; ++i) {
    at.points[i].acc = pointData[i][0];
    at.points[i].timeMilliseconds = pointData[i][1];
}

int ret = Wmx3Lib_cm.motion->StartAT(&at);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartAT error code is %d: %s\n", ret, errorString);
    return;
}
ret = Wmx3Lib_cm.motion->Wait(0);
if (ret != 0) {
    return;
}
