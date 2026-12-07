

// Write C++ code to demonstrate a position synchronous output(PSO) function of Axis 7 using the Equal, PositiveDirection, and NegativeDirection comparison type. Channel 0, 1, 2 are used, each with identical parameter settings except for the comparison type. The position synchronization comparison values are: 150, 300, 450, with the position synchronization output point at 6.0, 7.1, 8.2. Move Axis 7 to 500, with a speed of 1000, and acceleration and deceleration are set to 10000.
// Axes = [7]

EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
const EventControl::ComparisonType::T comparison[3] = {
    EventControl::ComparisonType::Equal,
    EventControl::ComparisonType::PositiveDirection,
    EventControl::ComparisonType::NegativeDirection
};
const unsigned int byteAddress[3] = {6, 7, 8};
const unsigned char bitAddress[3] = {0, 1, 2};
double points[3] = {150, 300, 450};
EventControl::ComparatorSource comparator{};
comparator.sourceType = EventControl::ComparatorSourceType::PosCommand;
comparator.axis = 7;

int ret = 0;
for (unsigned int channel = 0; channel < 3; ++channel) {
    EventControl::PSOStatus status{};
    ret = Wmx3Lib_EventCtl.GetPSOStatus(channel, &status);
    if (ret == 0 && status.enabled != 0) {
        ret = Wmx3Lib_EventCtl.StopPSO(channel);
    }
    EventControl::PSOOutput output{};
    output.outputType = EventControl::PSOOutputType::IOOutput;
    output.byteAddress = byteAddress[channel];
    output.bitAddress = bitAddress[channel];
    output.invert = 0;
    if (ret == 0) {
        ret = Wmx3Lib_EventCtl.SetPSOConfig(
            channel, comparison[channel], &comparator, &output, 0);
    }
    if (ret == 0) {
        ret = Wmx3Lib_EventCtl.SetPSOMultipleData(channel, 3, points);
    }
    if (ret != 0) {
        break;
    }
}
for (unsigned int channel = 0; channel < 3 && ret == 0; ++channel) {
    ret = Wmx3Lib_EventCtl.StartPSO(channel);
}
if (ret != 0) {
    for (unsigned int channel = 0; channel < 3; ++channel) {
        Wmx3Lib_EventCtl.StopPSO(channel);
    }
    std::cerr << "PSO setup failed\n";
    return;
}

Motion::PosCommand posCommand{};
posCommand.axis = 7;
posCommand.target = 500;
posCommand.profile = Profile::SetupTrapezoidal(1000, 10000, 10000);
ret = Wmx3Lib_cm.motion->StartPos(&posCommand);
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(7);
}
int cleanupRet = 0;
for (unsigned int channel = 0; channel < 3; ++channel) {
    const int channelRet = Wmx3Lib_EventCtl.StopPSO(channel);
    if (cleanupRet == 0) {
        cleanupRet = channelRet;
    }
}
if (ret != 0 || cleanupRet != 0) {
    std::cerr << "PSO motion or cleanup failed\n";
    return;
}

