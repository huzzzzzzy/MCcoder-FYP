
// Write C++ code to Execute a sequence of moving position command with blocking wait command.The moving distance of Axis 0 is 100, -100 and 100 with blocking wait.
// Axes = [0]

Motion::PosCommand pos{};
pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 1000;
pos.profile.acc = 10000;
pos.profile.dec = 10000;

const double distances[3] = {100, -100, 100};
for (double distance : distances) {
    pos.target = distance;
    int ret = Wmx3Lib_cm.motion->StartMov(&pos);
    if (ret != 0) {
        char errorString[256]{};
        Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
        std::printf("StartMov error code is %d: %s\n", ret, errorString);
        return;
    }
    ret = Wmx3Lib_cm.motion->Wait(0);
    if (ret != 0) {
        return;
    }
}
