

// Write C++ code to set the pitch error compensation table for Axis 0 with the following data points: (0, 10), (100, -10), (200, 15), (300, -15).The edgeDropoffDistance parameter is set to 50.Then, Axis 0 moves from -100 to the absolute position 300 at a speed of 100.
// Axes = [0]

Log WMX3Log(&Wmx3Lib);
WMX3Log.StopLog(0);
CoreMotionLogInput cmLogIn_0{};
cmLogIn_0.axisSelection.axisCount = 1;
cmLogIn_0.axisSelection.axis[0] = 0;
cmLogIn_0.axisOptions.compCommandPos = 1;
int ret = WMX3Log.SetLog(0, &cmLogIn_0);
if (ret != 0 || WMX3Log.StartLog(0) != 0) {
    std::cerr << "Log setup failed\n";
    return;
}

// Source correction: both moves use the requested velocity of 100.
Motion::PosCommand posCommand{};
posCommand.axis = 0;
posCommand.target = -100;
posCommand.profile = Profile::SetupTrapezoidal(100, 10000, 10000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
if (ret != 0) {
    WMX3Log.StopLog(0);
    std::cerr << "Initial Axis 0 motion failed\n";
    return;
}

Compensation Wmx3Lib_comp(&Wmx3Lib);
PitchErrorCompensationData pitchError{};
pitchError.enable = 1;
pitchError.pitchInterval = 100;
pitchError.pitchCount = 4;
pitchError.pitchOriginIndex = 0;
pitchError.pitchOriginPosition = 0;
pitchError.edgeDropoffDistance = 50;
const double compensationValues[4] = {10, -10, 15, -15};
for (int i = 0; i < pitchError.pitchCount; ++i) {
    pitchError.pitchCompensationValue[i] = compensationValues[i];
}
ret = Wmx3Lib_comp.SetPitchErrorCompensation(0, &pitchError);
if (ret != 0) {
    WMX3Log.StopLog(0);
    std::cerr << "SetPitchErrorCompensation error code is " << ret << '\n';
    return;
}

posCommand.target = 300;
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
WMX3Log.StopLog(0);
if (ret != 0) {
    std::cerr << "Final Axis 0 motion failed\n";
    return;
}

