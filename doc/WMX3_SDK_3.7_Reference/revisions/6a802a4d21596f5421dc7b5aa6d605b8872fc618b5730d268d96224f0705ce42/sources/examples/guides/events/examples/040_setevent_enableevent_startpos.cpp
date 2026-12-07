


//Write C++ code to set an event that triggers the output to set Output 2.0 to 1 when Axis 3 moves to the position of 2000. The event ID is 0.
 
    //Axes = [3]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    // CoreMotionEventOutput eventOut_Motion{};
    IOEventOutput eventOut_IO{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    // Source correction: the prompt specifies Axis 3 at position 2000.
    eventIN_Motion.input.equalPos.axis=3;
    eventIN_Motion.input.equalPos.pos=2000;

    //Set an I/O output bit.
    eventOut_IO.outputFunction = IOEventOutput::IOEventOutputType::SetIOOutBit;
    eventOut_IO.output.setIOOutBit.bitAddress =0;
    eventOut_IO.output.setIOOutBit.byteAddress = 2;
    eventOut_IO.output.setIOOutBit.invert = 0;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_IO, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 3 to position 2000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 3;
    posCommand.target = 2000;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(3);

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }
	
