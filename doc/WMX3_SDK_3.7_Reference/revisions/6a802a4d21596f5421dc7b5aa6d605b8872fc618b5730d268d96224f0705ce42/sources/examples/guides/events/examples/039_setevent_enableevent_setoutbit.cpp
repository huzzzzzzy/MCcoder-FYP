


//Write C++ code to set an event that triggers setting Output 2.0 to 1 when Output 1.0 equals 1. The event ID is 0.

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    IOEventInput eventIN_IO{};
    IOEventOutput eventOut_IO{};
    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    // Source correction: IOBit represents Output 1.0 equal to 1.
    eventIN_IO.inputFunction = IOEventInput::IOEventInputType::IOBit;
    eventIN_IO.input.ioBit.ioSourceType = IOSourceType::Output;
    eventIN_IO.input.ioBit.bitAddress = 0;
    eventIN_IO.input.ioBit.byteAddress = 1;

    //Set an I/O output bit.
    eventOut_IO.outputFunction = IOEventOutput::IOEventOutputType::SetIOOutBit;
    eventOut_IO.output.setIOOutBit.bitAddress =0;
    eventOut_IO.output.setIOOutBit.byteAddress = 2;
    eventOut_IO.output.setIOOutBit.invert = 0;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_IO, &eventOut_IO, posEventID);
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
    std::this_thread::sleep_for(std::chrono::milliseconds(10));
		
    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }

