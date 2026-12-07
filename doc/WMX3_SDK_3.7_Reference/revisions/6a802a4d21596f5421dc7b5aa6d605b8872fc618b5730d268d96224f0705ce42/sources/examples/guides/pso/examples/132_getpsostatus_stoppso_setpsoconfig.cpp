

// Write C++ code to demonstrate a position synchronous output(PSO) function of Axis 12 using the LessThan comparison type. The position synchronization comparison values of Axis 12 are: 100, 200, 300, with the position synchronization output point at 1.2. Move Axis 12 to 400, with a speed of 500, and acceleration and deceleration are set to 5000.
// Axes = [12]

EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
EventControl::PSOStatus psoStatus{};
int ret = Wmx3Lib_EventCtl.GetPSOStatus(0, &psoStatus);
if (ret != 0) {
    std::cerr << "GetPSOStatus error code is " << ret << '\n';
    return;
}
if (psoStatus.enabled != 0) {
    ret = Wmx3Lib_EventCtl.StopPSO(0);
    if (ret != 0) {
        std::cerr << "StopPSO error code is " << ret << '\n';
        return;
    }
}

EventControl::PSOOutput psoOutput{};
psoOutput.outputType = EventControl::PSOOutputType::IOOutput;
psoOutput.byteAddress = 1;
psoOutput.bitAddress = 2;
psoOutput.invert = 0;
EventControl::ComparatorSource comparator{};
comparator.sourceType = EventControl::ComparatorSourceType::PosCommand;
comparator.axis = 12;

ret = Wmx3Lib_EventCtl.SetPSOConfig(
    0, EventControl::ComparisonType::LessThan, &comparator, &psoOutput, 0);
double points[3] = {100, 200, 300};
if (ret == 0) {
    ret = Wmx3Lib_EventCtl.SetPSOMultipleData(0, 3, points);
}
int psoCount = 0;
if (ret == 0) {
    ret = Wmx3Lib_EventCtl.GetPSODataCount(0, &psoCount);
}
if (ret == 0 && psoCount == 3) {
    ret = Wmx3Lib_EventCtl.StartPSO(0);
}
if (ret != 0 || psoCount != 3) {
    std::cerr << "PSO channel 0 setup failed\n";
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 12;
posCommand.target = 400;
posCommand.profile = Profile::SetupTrapezoidal(500, 5000, 5000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(12);
}
const int stopRet = Wmx3Lib_EventCtl.StopPSO(0);
if (ret != 0 || stopRet != 0) {
    std::cerr << "PSO motion or cleanup failed\n";
    return;
}

