// Write C++ code to move Axis 0 to position 180 with 1000 velocity, and then move Axis 0 by a 200 distance and 2000 velocity.
// Write C++ code to Start an absolute position command of Axis 0 to position 180 with 1000 velocity, and then start a relative position command of Axis 0 by a 200 distance and 2000 velocity.
// Axes = [0]

Motion::PosCommand posCommand{};
posCommand.axis = 0;
posCommand.target = 180;
posCommand.profile.type = ProfileType::Trapezoidal;
posCommand.profile.velocity = 1000;
posCommand.profile.acc = 10000;
posCommand.profile.dec = 10000;

// Execute command to move from current position to specified absolute position.
int ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPos error code is %d: %s\n", ret, errorString);
    return;
}
Wmx3Lib_cm.motion->Wait(0);

// Execute a relative position command of 200 with velocity 2000.
posCommand.target = 200;
posCommand.profile.velocity = 2000;
ret = Wmx3Lib_cm.motion->StartMov(&posCommand);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartMov error code is %d: %s\n", ret, errorString);
    return;
}
Wmx3Lib_cm.motion->Wait(0);
