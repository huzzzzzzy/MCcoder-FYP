
// Write C++ code to Executes a path interpolation of Axis 0 and 1 with a rotation Axis 2 and the velocity is 100. Sequence consisting of four linear interpolations and enable rotating the X and Y axes around the center of rotation. The center of rotation is (50,50). The positions of four linear interpolations are: (100,0),(100,100),(0,100),(0,0). First linearly interpolate to Point 2, then sleep 0.2s, and linearly interpolate to the last point, then sleep 0.2s, and linearly interpolate to Point 0.
// Axes = [0, 1, 2]

AdvancedMotion Wmx3Lib_adv(&Wmx3Lib);
auto reportAdvError = [&](const char* api, int code) {
    char errorString[256]{};
    Wmx3Lib_adv.ErrorToString(code, errorString, sizeof(errorString));
    std::printf("%s error code is %d: %s\n", api, code, errorString);
};
Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
int ret = Wmx3Lib_adv.advMotion->CreatePathIntplWithRotationBuffer(0, 1000);
if (ret != 0) {
    reportAdvError("WMX3 advanced-motion API", ret);
    return;
}

AdvMotion::PathIntplWithRotationConfiguration conf{};
conf.axis[0] = 0;
conf.axis[1] = 1;
conf.rotationalAxis = 2;
conf.centerOfRotation[0] = 50;
conf.centerOfRotation[1] = 50;
conf.angleCorrectionProfile.type = ProfileType::Trapezoidal;
conf.angleCorrectionProfile.velocity = 200;
conf.angleCorrectionProfile.acc = 1800;
conf.angleCorrectionProfile.dec = 1800;
ret = Wmx3Lib_adv.advMotion->SetPathIntplWithRotationConfiguration(0, &conf);
if (ret == 0) {
    ret = Wmx3Lib_cm.config->SetSingleTurn(2, true, 360000);
}
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
    return;
}

AdvMotion::PathIntplWithRotationCommand path{};
path.numPoints = 4;
const double targets[4][2] = {{100,0}, {100,100}, {0,100}, {0,0}};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    path.point[i].type = AdvMotion::PathIntplSegmentType::Linear;
    path.point[i].profile.type = ProfileType::Trapezoidal;
    path.point[i].profile.velocity = 100;
    path.point[i].profile.acc = 2000;
    path.point[i].profile.dec = 2000;
    path.point[i].target[0] = targets[i][0];
    path.point[i].target[1] = targets[i][1];
}
ret = Wmx3Lib_adv.advMotion->AddPathIntplWithRotationCommand(0, &path);
if (ret != 0) {
    Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
    Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
    return;
}

auto waitForIdle = [&]() -> bool {
    AdvMotion::PathIntplWithRotationStatus status{};
    for (unsigned int elapsed = 0; elapsed <= 50000; elapsed += 100) {
        ret = Wmx3Lib_adv.advMotion->GetPathIntplWithRotationStatus(0, &status);
        if (ret != 0) {
            return false;
        }
        if (status.state == AdvMotion::PathIntplWithRotationState::Idle) {
            return true;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(100));
    }
    std::printf("PathIntplWithRotation timed out.\n");
    return false;
};

ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(
    0, static_cast<unsigned int>(2));
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
bool sequenceOk = ret == 0 && waitForIdle();
if (sequenceOk) {
    std::this_thread::sleep_for(std::chrono::milliseconds(200));
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(0);
    if (ret == 0) {
        ret = Wmx3Lib_cm.motion->Wait(0);
    }
    sequenceOk = ret == 0 && waitForIdle();
}
if (sequenceOk) {
    std::this_thread::sleep_for(std::chrono::milliseconds(200));
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(
        0, static_cast<unsigned int>(0));
    if (ret == 0) {
        ret = Wmx3Lib_cm.motion->Wait(0);
    }
    sequenceOk = ret == 0 && waitForIdle();
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
const int singleTurnRet = Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
if (!sequenceOk || freeRet != 0 || singleTurnRet != 0) {
    return;
}
