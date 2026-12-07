

// Write C++ code to set the positive direction BacklashCompensation for Axis 14. Then, Move Axis 14 from 0 to the absolute position 300 at a speed of 1000.
// Axes = [14]

Log WMX3Log(&Wmx3Lib);
WMX3Log.StopLog(0);
CoreMotionLogInput cmLogIn_0{};
cmLogIn_0.axisSelection.axisCount = 1;
cmLogIn_0.axisSelection.axis[0] = 14;
cmLogIn_0.axisOptions.compCommandPos = 1;
int ret = WMX3Log.SetLog(0, &cmLogIn_0);
if (ret != 0 || WMX3Log.StartLog(0) != 0) {
    std::cerr << "Log setup failed\n";
    return;
}

Compensation Wmx3Lib_comp(&Wmx3Lib);
BacklashCompensationData backlash{};
backlash.enable = 1;
backlash.offsetDirection = 1;
backlash.backlashHigh = 20;
backlash.backlashLow = 5;
backlash.distanceHigh = 200;
backlash.distanceLow = 100;
ret = Wmx3Lib_comp.SetBacklashCompensation(14, &backlash);
if (ret != 0) {
    WMX3Log.StopLog(0);
    std::cerr << "SetBacklashCompensation error code is " << ret << '\n';
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 14;
posCommand.target = 300;
posCommand.profile = Profile::SetupTrapezoidal(1000, 10000, 10000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(14);
}
const int disableRet = Wmx3Lib_comp.DisableBacklashCompensation(14);
WMX3Log.StopLog(0);
if (ret != 0 || disableRet != 0) {
    std::cerr << "Axis 14 motion or compensation cleanup failed\n";
    return;
}

