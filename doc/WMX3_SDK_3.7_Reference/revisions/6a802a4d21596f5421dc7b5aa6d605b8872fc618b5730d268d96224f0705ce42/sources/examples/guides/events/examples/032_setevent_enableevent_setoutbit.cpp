


// Write C++ code to Set an event to trigger a absolute position command of Axis 6 with 100 distance and 1000 velocity, when Output 1.0 = 1. Event id is 0.

   // Axes = [6]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    // Source correction: IOBit represents Output 1.0 equal to 1.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.ioBit.bitAddress = 0;
    eventIN_IO.input.ioBit.byteAddress = 1;
 
    //Starts a position command for which an absolute target position is specified.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartSinglePos;
    // Source correction: the prompt specifies Axis 6.
    eventOut_Motion.output.startSinglePos.axis = 6;
    eventOut_Motion.output.startSinglePos.type = ProfileType::Trapezoidal;
    eventOut_Motion.output.startSinglePos.target = 100;
    eventOut_Motion.output.startSinglePos.velocity = 1000;
    eventOut_Motion.output.startSinglePos.acc = 10000;
    eventOut_Motion.output.startSinglePos.dec = 10000;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Set Output 1.0 = 1 to trigger the motion
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x01); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(6);
	
    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }


