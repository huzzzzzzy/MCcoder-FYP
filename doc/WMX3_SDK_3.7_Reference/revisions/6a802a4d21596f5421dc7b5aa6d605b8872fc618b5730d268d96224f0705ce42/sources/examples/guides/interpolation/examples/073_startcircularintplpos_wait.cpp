
// Write C++ code to Execute an absolute position triggered circular interpolation motion command.Control Axis 0 and Axis 1 to perform a clockwise circular interpolation with a 50 radius to pisition (100, 0) at a velocity of 1000. Wait for 1 millisecond, then execute the trigger circular interpolation motion command. When the remaining distance of Axis 0 is 80, trigger Axis 0 and Axis 1 to perform a clockwise circular interpolation (200, 0).
// Axes = [0, 1]

Motion::RadiusAndEndCircularIntplCommand cir{};
cir.axis[0] = 0;
cir.axis[1] = 1;
cir.endPos[0] = 100;
cir.endPos[1] = 0;
cir.radius = 50;
cir.clockwise = 1;
cir.profile.type = ProfileType::Trapezoidal;
cir.profile.velocity = 1000;
cir.profile.acc = 10000;
cir.profile.dec = 10000;

int ret = Wmx3Lib_cm.motion->StartCircularIntplPos(&cir);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartCircularIntplPos error code is %d: %s\n", ret, errorString);
    return;
}

std::this_thread::sleep_for(std::chrono::milliseconds(1));
cir.endPos[0] = 200;
cir.endPos[1] = 0;
Trigger trig{};
trig.triggerAxis = 0;
trig.triggerType = TriggerType::RemainingDistance;
trig.triggerValue = 80;
ret = Wmx3Lib_cm.motion->StartCircularIntplPos(&cir, &trig);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartCircularIntplPos trigger error code is %d: %s\n", ret, errorString);
    return;
}

AxisSelection axisSel{};
axisSel.axisCount = 2;
axisSel.axis[0] = 0;
axisSel.axis[1] = 1;
ret = Wmx3Lib_cm.motion->Wait(&axisSel);
if (ret != 0) {
    return;
}
