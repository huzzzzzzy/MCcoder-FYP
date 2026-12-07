

// Write C++ code to Execute path interpolation with look ahead of Axis 6 and Axis 1 with velocity 1000, composite acceleration 2000, and the acceleration limit for each axis is 1500, and the velocity limit for Axis 6 and 1 is 700 and 500,  with a sample distance 100, consisting of four linear interpolations: (100,0),(100,100),(0,100),(0,0), while the smoothRadius are 12.5, 25 and 50.
// Axes = [6, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 6;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
conf.stopOnEmptyBuffer = true;
conf.sampleDistance = 100;
conf.accLimit[0] = 1500;
conf.accLimit[1] = 1500;
conf.velocityLimit[0] = 700;
conf.velocityLimit[1] = 500;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100, 0}, {100, 100}, {0, 100}, {0, 0}};
const double smoothRadius[4] = {12.5, 25, 50, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 6;
    point.data.linear.axis[1] = 1;
    point.data.linear.target[0] = targets[i][0];
    point.data.linear.target[1] = targets[i][1];
    point.data.linear.smoothRadius = smoothRadius[i];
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

ret = Wmx3Lib_cm.motion->Wait(6);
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

