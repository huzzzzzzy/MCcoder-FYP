


//Write C++ code to set an event that triggers Axis 2 to stop when Output 1.0 equals 1. The event ID is 0.

   //Axes = [2]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    // Source correction: IOBit, not NotIOBit, represents Output 1.0 equal to 1.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.ioBit.bitAddress = 0;
    eventIN_IO.input.ioBit.byteAddress = 1;

    //Stops the motion of an axis that is executing a motion command in Position or Velocity mode.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StopSingleAxis;
    // Source correction: the prompt specifies Axis 2.
    eventOut_Motion.output.stopSingleAxis.axis = 2;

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
    Wmx3Lib_cm.motion->Wait(2);
	
    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }


