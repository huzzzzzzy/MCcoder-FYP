

// Write C++ code to set the pitch error compensation table for Axis 9 with the following data points: (0, 10), (100, -10), (200, 15), (300, -15). Then, Axis 9 moves from 0 to the absolute position 300 at a speed of 1000.
// Axes = [9]

// Stop logging just in case it is already active.
Log WMX3Log(&Wmx3Lib);
WMX3Log.StopLog(0);
std::this_thread::sleep_for(std::chrono::milliseconds(10));

// Log the command position after compensation offsets have been applied.
CoreMotionLogInput cmLogIn_0{};
cmLogIn_0.axisSelection.axisCount = 1;
cmLogIn_0.axisSelection.axis[0] = 9;
cmLogIn_0.axisOptions.compCommandPos = 1;
int ret = WMX3Log.SetLog(0, &cmLogIn_0);
if (ret != 0 || WMX3Log.StartLog(0) != 0) {
    std::cerr << "Log setup failed\n";
    return;
}

Compensation Wmx3Lib_comp(&Wmx3Lib);
PitchErrorCompensationData pitchError{};
pitchError.enable = 1;
pitchError.pitchInterval = 100;
pitchError.pitchCount = 4;
pitchError.pitchOriginIndex = 0;
pitchError.pitchOriginPosition = 0;
const double compensationValues[4] = {10, -10, 15, -15};
for (int i = 0; i < pitchError.pitchCount; ++i) {
    pitchError.pitchCompensationValue[i] = compensationValues[i];
}
ret = Wmx3Lib_comp.SetPitchErrorCompensation(9, &pitchError);
if (ret != 0) {
    WMX3Log.StopLog(0);
    std::cerr << "SetPitchErrorCompensation error code is " << ret << '\n';
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 9;
posCommand.target = 300;
posCommand.profile = Profile::SetupTrapezoidal(1000, 10000, 10000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(9);
}
WMX3Log.StopLog(0);
if (ret != 0) {
    std::cerr << "Axis 9 motion failed\n";
    return;
}

