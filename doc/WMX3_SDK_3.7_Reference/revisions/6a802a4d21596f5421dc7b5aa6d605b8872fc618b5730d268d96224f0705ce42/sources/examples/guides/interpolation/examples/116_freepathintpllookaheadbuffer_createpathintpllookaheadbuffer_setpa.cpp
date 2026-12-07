

// Write C++ code to Execute path interpolation with look ahead of Axis 7, 1 and 2 with velocity 100, composite acceleration 1000, and the acceleration limit for Axis 7, 1 and 2 is 300, 600 and 900, with a sample distance 100, consisting of three linear interpolations: (40,60,70),(30,20,120),(0,0,0), while the smoothRadius is 5.
// Axes = [7, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 3;
conf.axis[0] = 7;
conf.axis[1] = 1;
conf.axis[2] = 2;
conf.compositeVel = 100;
conf.compositeAcc = 1000;
conf.sampleDistance = 100;
conf.stopOnEmptyBuffer = true;
conf.accLimit[0] = 300;
conf.accLimit[1] = 600;
conf.accLimit[2] = 900;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 3;
const double targets[3][3] = {{40, 60, 70}, {30, 20, 120}, {0, 0, 0}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 3;
    point.data.linear.axis[0] = 7;
    point.data.linear.axis[1] = 1;
    point.data.linear.axis[2] = 2;
    for (unsigned int j = 0; j < 3; ++j) {
        point.data.linear.target[j] = targets[i][j];
    }
    point.data.linear.smoothRadius = (i < 2) ? 5 : 0;
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplLookaheadCommand(0, &path);
if (ret != 0) {
    std::cerr << "AddPathIntplLookaheadCommand error code is " << ret << '\n';
    return;
}
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

ret = Wmx3Lib_cm.motion->Wait(7);
AdvMotion::PathIntplLookaheadStatus pathStatus{};
int timeoutCounter = 0;
ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
while (ret == 0 &&
       pathStatus.state != AdvMotion::PathIntplLookaheadState::Stopped &&
       timeoutCounter <= 500) {
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    ++timeoutCounter;
    ret = Wmx3Lib_adv.advMotion->GetPathIntplLookaheadStatus(0, &pathStatus);
}
if (ret != 0 || timeoutCounter > 500) {
    std::cerr << "PathIntplLookahead status error or running timeout\n";
    return;
}
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

