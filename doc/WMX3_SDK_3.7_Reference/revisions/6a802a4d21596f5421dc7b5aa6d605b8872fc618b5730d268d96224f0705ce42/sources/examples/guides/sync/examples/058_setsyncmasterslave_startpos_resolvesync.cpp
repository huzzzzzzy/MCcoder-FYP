
// Write C++ code to Establish synchronous control between master axis 0 and a slave axis 1, then move Axis 0 to position 188 with velocity 1200.
// Axes = [0, 1]

int ret = Wmx3Lib_cm.sync->SetSyncMasterSlave(0, 1);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("SetSyncMasterSlave error code is %d: %s\n", ret, errorString);
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 0;
posCommand.target = 188;
posCommand.profile.type = ProfileType::Trapezoidal;
posCommand.profile.velocity = 1200;
posCommand.profile.acc = 10000;
posCommand.profile.dec = 10000;
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("StartPos error code is %d: %s\n", ret, errorString);
    Wmx3Lib_cm.sync->ResolveSync(1);
    return;
}
ret = Wmx3Lib_cm.motion->Wait(0);
if (ret != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(ret, errorString, sizeof(errorString));
    std::printf("Wait error code is %d: %s\n", ret, errorString);
}
int resolveRet = Wmx3Lib_cm.sync->ResolveSync(1);
if (resolveRet != 0) {
    char errorString[256]{};
    Wmx3Lib_cm.ErrorToString(resolveRet, errorString, sizeof(errorString));
    std::printf("ResolveSync error code is %d: %s\n", resolveRet, errorString);
    return;
}
if (ret != 0) {
    return;
}
