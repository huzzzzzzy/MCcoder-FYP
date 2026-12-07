
// Write C++ code to Start the motion for a path interpolation with look ahead channel 0 for Axis 0 and 1, with velocity 500, the 1st to 4th points are (100, 0) with smoothRadius as 12.5, (100, 100) with smoothRadius as 25,(0, 100) with smoothRadius as 50, and(0, 0).
// Axes = [0, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
std::this_thread::sleep_for(std::chrono::milliseconds(100));
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("CreatePathIntplLookaheadBuffer error code is %d: %s\n", ret, errorString);
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 0;
conf.axis[1] = 1;
conf.compositeVel = 500;
conf.compositeAcc = 10000;
conf.sampleDistance = 100;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100, 0}, {100, 100}, {0, 100}, {0, 0}};
const double radii[4] = {12.5, 25, 50, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    path.point[i].data.linear.axisCount = 2;
    path.point[i].data.linear.axis[0] = 0;
    path.point[i].data.linear.axis[1] = 1;
    path.point[i].data.linear.target[0] = targets[i][0];
    path.point[i].data.linear.target[1] = targets[i][1];
    path.point[i].data.linear.smoothRadius = radii[i];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
}
if (ret == 0) {
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 0;
    axisSel.axis[1] = 1;
    ret = Wmx3Lib_cm.motion->Wait(&axisSel);
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0 || freeRet != 0) {
    const int reportRet = ret != 0 ? ret : freeRet;
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(reportRet, errorString, sizeof(errorString));
    std::printf("PathIntplLookahead error code is %d: %s\n", reportRet, errorString);
    return;
}
