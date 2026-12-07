

// Write C++ code to Execute path interpolation with look ahead of Axis 8, 1 and 2 with velocity 1000, and Axis 3 as the auxiliary axis, consisting of two circular interpolations defined as (throughPos0,throughPos1,throughPos2,endPos0,endPos1,endPos2,auxiliaryTarget): (70.71,29.29,0,100,100,0,50),(29.29,70.71,0,0,0,0,100).
// Axes = [8, 1, 2, 3]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 4;
conf.axis[0] = 8;
conf.axis[1] = 1;
conf.axis[2] = 2;
conf.axis[3] = 3;
conf.compositeVel = 1000;
conf.compositeAcc = 4000;
conf.stopOnEmptyBuffer = true;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 2;
const double throughPos[2][3] = {{70.71, 29.29, 0}, {29.29, 70.71, 0}};
const double endPos[2][3] = {{100, 100, 0}, {0, 0, 0}};
const double auxiliaryTarget[2] = {50, 100};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::ThroughAndEnd3DCircular;
    auto &circular = point.data.throughAndEnd3DCircular;
    circular.axis[0] = 8;
    circular.axis[1] = 1;
    circular.axis[2] = 2;
    for (unsigned int j = 0; j < 3; ++j) {
        circular.throughPos[j] = throughPos[i][j];
        circular.endPos[j] = endPos[i][j];
    }
    circular.auxiliaryAxisCount = 1;
    circular.auxiliaryAxis[0] = 3;
    circular.auxiliaryTarget[0] = auxiliaryTarget[i];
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

ret = Wmx3Lib_cm.motion->Wait(8);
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

