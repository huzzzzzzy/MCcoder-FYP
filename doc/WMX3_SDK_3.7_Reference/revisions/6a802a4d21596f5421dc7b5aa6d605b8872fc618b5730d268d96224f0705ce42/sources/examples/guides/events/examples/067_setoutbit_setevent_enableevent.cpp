
// Write C++ code to Set an event to trigger a relative position command of Axis 0 with 100 distance and 1000 velocity, when Output 1.0 = 0. Event id is 10.
// Axes = [0]

EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
IO Wmx3Lib_Io(&Wmx3Lib);

// Source correction: establish the non-triggering value first, then transition Output 1.0 to 0 after enabling the NotIOBit event.
int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x01);
if (ret != 0) {
    return;
}

IOEventInput eventIN_IO{};
eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NotIOBit;
eventIN_IO.input.notIOBit.ioSourceType = IOSourceType::Output;
eventIN_IO.input.notIOBit.byteAddress = 1;
eventIN_IO.input.notIOBit.bitAddress = 0;

CoreMotionEventOutput eventOut_Motion{};
eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartSingleMov;
eventOut_Motion.output.startSingleMov.axis = 0;
eventOut_Motion.output.startSingleMov.type = ProfileType::Trapezoidal;
eventOut_Motion.output.startSingleMov.target = 100;
eventOut_Motion.output.startSingleMov.velocity = 1000;
eventOut_Motion.output.startSingleMov.acc = 10000;
eventOut_Motion.output.startSingleMov.dec = 10000;

int eventID = 10;
ret = Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, 10);
if (ret == 0) {
    ret = Wmx3Lib_EventCtl.EnableEvent(eventID, 1);
}
if (ret == 0) {
    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x00);
}
if (ret == 0) {
    ret = Wmx3Lib_cm.motion->Wait(0);
}
const int removeRet = Wmx3Lib_EventCtl.RemoveEvent(eventID);
if (ret != 0 || removeRet != 0) {
    const int reportRet = ret != 0 ? ret : removeRet;
    char errorString[256]{};
    Wmx3Lib_EventCtl.ErrorToString(reportRet, errorString, sizeof(errorString));
    std::printf("Event error code is %d: %s\n", reportRet, errorString);
    return;
}
