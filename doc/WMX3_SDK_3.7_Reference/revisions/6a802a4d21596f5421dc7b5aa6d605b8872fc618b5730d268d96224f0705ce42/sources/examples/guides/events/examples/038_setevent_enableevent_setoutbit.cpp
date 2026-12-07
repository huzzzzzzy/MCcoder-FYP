


//Write C++ code to set an event that triggers an emergency stop of the system when Output 1.0 equals 0. The event ID is 0.

   //Axes = [0]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    CoreMotionEventOutput eventOut_Motion{};
    // Event ID
    constexpr int posEventID = 0;
	
    //Set the event input.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::NotIOBit;
    eventIN_IO.input.notIOBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.notIOBit.bitAddress = 0;
    eventIN_IO.input.notIOBit.byteAddress = 1;

    //Executes an emergency stop.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::ExecEStop;
    eventOut_Motion.output.execEStop.eStopLevel=EStopLevel::Level1; //Level1 :Command all axes to decelerate to a stop at the E-Stop Dec deceleration. Depending on the E-Stop Level 1 Type parameter, a servo off signal may be sent to each axis after it stops.
                                                            //Final :Immediately send a servo off signal to all axes.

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
    // Source correction: set Output 1.0 = 0 to satisfy the prompt's trigger condition.
    IO Wmx3Lib_Io(&Wmx3Lib);
    if (const int ret = Wmx3Lib_Io.SetOutBit(0x01, 0x00, 0x00); ret != 0) {
        char errorString[256]{};
        IO::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "SetOutBit error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(0);

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

