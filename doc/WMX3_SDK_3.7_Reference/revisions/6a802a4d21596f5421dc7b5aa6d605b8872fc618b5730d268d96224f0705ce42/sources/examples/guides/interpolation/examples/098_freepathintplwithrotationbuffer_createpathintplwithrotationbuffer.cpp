
// Write C++ code to Executes a path interpolation of Axis 0 and 1 with a rotation Axis 2 and with a Z axis 3, the center of rotation is (75,75) and the velocity is 1000. There are 7 segments. 1)Linear interpolation to (100,0) and Z axis to 25; 2)Circular interpolation to (150,50) with center (100,50) and Z axis to 50; 3)Linear interpolation to (150,100) and Z axis to 75; 4)Circular interpolation to (100,150) with center (100,100) and Z axis to 100; 5)Linear interpolation to (50,150) and Z axis to 125; 6)Circular interpolation to (100,150) with center (50,100) and Z axis to 150; 7)Linear interpolation to (0,0) and Z axis to 175.
// Axes = [0, 1, 2, 3]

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
conf.centerOfRotation[0] = 75;
conf.centerOfRotation[1] = 75;
conf.enableConstProfile = 1;
conf.angleCorrectionMinimumAngle = 0.01;
conf.enableZAxis = 1;
conf.zAxis = 3;
conf.angleCorrectionProfile.type = ProfileType::Trapezoidal;
conf.angleCorrectionProfile.velocity = 900;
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
path.numPoints = 7;
const double targets[7][2] = {
    {100,0}, {150,50}, {150,100}, {100,150},
    {50,150}, {0,100}, {0,0},
};
const double centers[7][2] = {
    {0,0}, {100,50}, {0,0}, {100,100},
    {0,0}, {50,100}, {0,0},
};
for (unsigned int i = 0; i < path.numPoints; ++i) {
    const bool circular = (i == 1 || i == 3 || i == 5);
    path.point[i].type = circular
        ? AdvMotion::PathIntplSegmentType::Circular
        : AdvMotion::PathIntplSegmentType::Linear;
    path.point[i].target[0] = targets[i][0];
    path.point[i].target[1] = targets[i][1];
    path.point[i].zAxisTarget = 25.0 * (i + 1);
    if (circular) {
        path.point[i].direction = 1;
        path.point[i].centerPos[0] = centers[i][0];
        path.point[i].centerPos[1] = centers[i][1];
    }
}
path.point[0].profile.type = ProfileType::Trapezoidal;
path.point[0].profile.velocity = 1000;
path.point[0].profile.acc = 2000;
path.point[0].profile.dec = 2000;

// Source correction: segment 6 must end at (0,100), as required by the
// center (50,100) arc and by the official sample sequence.
ret = Wmx3Lib_adv.advMotion->AddPathIntplWithRotationCommand(0, &path);
if (ret == 0) {
    ret = Wmx3Lib_adv.advMotion->StartPathIntplWithRotation(0);
}
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
AdvMotion::PathIntplWithRotationStatus status{};
bool idle = false;
for (unsigned int elapsed = 0; ret == 0 && elapsed <= 50000; elapsed += 100) {
    ret = Wmx3Lib_adv.advMotion->GetPathIntplWithRotationStatus(0, &status);
    if (ret != 0 || status.state == AdvMotion::PathIntplWithRotationState::Idle) {
        idle = ret == 0;
        break;
    }
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
}
const int freeRet = Wmx3Lib_adv.advMotion->FreePathIntplWithRotationBuffer(0);
const int singleTurnRet = Wmx3Lib_cm.config->SetSingleTurn(2, false, 360000);
if (ret != 0 || !idle || freeRet != 0 || singleTurnRet != 0) {
    return;
}
