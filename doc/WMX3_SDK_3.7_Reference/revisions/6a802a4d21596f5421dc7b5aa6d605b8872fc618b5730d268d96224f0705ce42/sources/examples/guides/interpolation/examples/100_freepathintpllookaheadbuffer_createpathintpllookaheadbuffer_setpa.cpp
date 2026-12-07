
// Write C++ code to Execute path interpolation with look ahead of Axis 5 and Axis 1 with velocity 1000, consisting of four linear interpolations: (100,0),(100,100),(0,100),(0,0). First start executing it for 0.5s, then stop and sleep for 1s, and then resume it.
// Axes = [5, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
constexpr int channel = 5;
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(channel, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 5;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(channel, &conf);
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    path.point[i].data.linear.axisCount = 2;
    path.point[i].data.linear.axis[0] = 5;
    path.point[i].data.linear.axis[1] = 1;
    path.point[i].data.linear.target[0] = targets[i][0];
    path.point[i].data.linear.target[1] = targets[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(channel, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(channel);
}
if (ret == 0) {
    std::this_thread::sleep_for(std::chrono::milliseconds(500));
    ret = Wmx3Lib_adv.advMotion->StopPathIntplLookahead(channel);
}
if (ret == 0) {
    std::this_thread::sleep_for(std::chrono::milliseconds(1000));
    ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(channel);
}

if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(5);
}
AdvMotion::PathIntplLookaheadStatus status{};
bool stopped = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(channel, &status);
    if (ret != 0) {
        break;
    }
    if (status.state == AdvMotion::PathIntplLookaheadState::Stopped) {
        stopped = true;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(channel);
if (ret != 0 || !stopped || freeRet != 0) {
    return;
}
