// Write C++ code to Execute path interpolation with look ahead of Axis 7 and Axis 1 with velocity 1000, with a sample distance 100, consisting of four linear interpolations: (100,0),(100,100),(0,100),(0,0), while the smoothRadius are 12.5, 25 and 50.
// Axes = [7, 1]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);

// Create the path interpolation with look ahead buffer.
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplLookaheadBuffer(0, 1000);
if (ret != 0) {
    std::cerr << "CreatePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

// Configure the path interpolation with look ahead channel.
AdvMotion::PathIntplLookaheadConfiguration conf{};
conf.axisCount = 2;
conf.axis[0] = 7;
conf.axis[1] = 1;
conf.compositeVel = 1000;
conf.compositeAcc = 2000;
// The commanded axes will automatically change to Idle after all commands have executed.
conf.stopOnEmptyBuffer = true;
// Sample the profile at every specified distance along the path.
conf.sampleDistance = 100;
ret = Wmx3Lib_adv.advMotion->SetPathIntplLookaheadConfiguration(0, &conf);
if (ret != 0) {
    std::cerr << "SetPathIntplLookaheadConfiguration error code is " << ret << '\n';
    return;
}

// Add the path interpolation with look ahead commands.
AdvMotion::PathIntplLookaheadCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100, 0}, {100, 100}, {0, 100}, {0, 0}};
const double smoothRadius[4] = {12.5, 25, 50, 0};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    auto &point = path.point[i];
    point.type = AdvMotion::PathIntplLookaheadSegmentType::Linear;
    point.data.linear.axisCount = 2;
    point.data.linear.axis[0] = 7;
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

// Execute path interpolation with look ahead.
ret = Wmx3Lib_adv.advMotion->StartPathIntplLookahead(0);
if (ret != 0) {
    std::cerr << "StartPathIntplLookahead error code is " << ret << '\n';
    return;
}

// Wait for the path interpolation with look ahead to complete.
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

// Free the buffer only when the channel is no longer using it.
ret = Wmx3Lib_adv.advMotion->FreePathIntplLookaheadBuffer(0);
if (ret != 0) {
    std::cerr << "FreePathIntplLookaheadBuffer error code is " << ret << '\n';
    return;
}

