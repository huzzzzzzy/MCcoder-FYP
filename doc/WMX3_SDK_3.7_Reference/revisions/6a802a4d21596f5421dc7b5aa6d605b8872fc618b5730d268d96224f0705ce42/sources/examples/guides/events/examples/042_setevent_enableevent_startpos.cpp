


//Write C++ code to set an event that triggers the output to move Axis 1 to the position of 100 when Axis 0 moves to the position of 1000. The event ID is 0.

    //Axes = [0,1]

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    CoreMotionEventOutput eventOut_Motion{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventIN_Motion.input.equalPos.axis=0;
    eventIN_Motion.input.equalPos.pos=1000;

    //Starts a position command for which an absolute target position is specified.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartSinglePos;
    eventOut_Motion.output.startSinglePos.axis = 1;
    eventOut_Motion.output.startSinglePos.type = ProfileType::Trapezoidal;
    eventOut_Motion.output.startSinglePos.target = 100;
    eventOut_Motion.output.startSinglePos.velocity = 1000;
    eventOut_Motion.output.startSinglePos.acc = 10000;
    eventOut_Motion.output.startSinglePos.dec = 10000;

    // Set input events, output events, and event addresses.
    int eventID{};
    if (const int ret =
            Wmx3Lib_EventCtl.SetEvent(&eventID, &eventIN_Motion, &eventOut_Motion, posEventID);
        ret != 0) {
        std::cerr << "SetEvent error code is " << ret << std::endl;
        return;
    }
    // EnableEvent
    Wmx3Lib_EventCtl.EnableEvent(eventID, 1);

    std::this_thread::sleep_for(std::chrono::milliseconds(10));
    // Start an absolute position command of Axis 0 to position 10000 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 0;
    posCommand.target = 10000;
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
    Wmx3Lib_cm.motion->Wait(0);

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }
 

