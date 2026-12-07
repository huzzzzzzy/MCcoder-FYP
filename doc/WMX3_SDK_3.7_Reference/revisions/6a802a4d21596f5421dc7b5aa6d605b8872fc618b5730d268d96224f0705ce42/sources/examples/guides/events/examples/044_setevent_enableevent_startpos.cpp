


//Write C++ code to set an event that triggers a multi-axis relative  position command for Axis 1 and Axis 2 when Axis 0 moves to the position of 1000. The target position for Axis 0 is 100 with a velocity of 1000, and the target position for Axis 1 is 200 with a velocity of 1000. The event ID is 0.

    //Axes = [0,1,2]
    // Source correction: the output axes named in the first sentence are Axis 1 and Axis 2;
    // the later "Axis 0/Axis 1" target labels are copied incorrectly.

    EventControl Wmx3Lib_EventCtl(&Wmx3Lib);
    CoreMotionEventInput eventIN_Motion{};
    CoreMotionEventOutput eventOut_Motion{};

    // Event ID
    constexpr int posEventID = 0;

    //Set the event input.
    eventIN_Motion.inputFunction=CoreMotionEventInput::CoreMotionEventInputType::EqualPos;
    eventIN_Motion.input.equalPos.axis=0;
    eventIN_Motion.input.equalPos.pos=1000;

    //Starts position commands for which relative target positions are specified for multiple axes.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartMultipleMov;
    eventOut_Motion.output.startMultipleMov.axisCount=2;
    eventOut_Motion.output.startMultipleMov.axis[0] = 1;
    eventOut_Motion.output.startMultipleMov.axis[1] = 2;
    eventOut_Motion.output.startMultipleMov.type[0] = ProfileType::Trapezoidal;
    eventOut_Motion.output.startMultipleMov.type[1] = ProfileType::Trapezoidal;
    eventOut_Motion.output.startMultipleMov.velocity[0] = 1000;
    eventOut_Motion.output.startMultipleMov.velocity[1] = 1000;
    eventOut_Motion.output.startMultipleMov.acc[0] = 10000;
    eventOut_Motion.output.startMultipleMov.acc[1] = 10000;
    eventOut_Motion.output.startMultipleMov.dec[0] = 10000;
    eventOut_Motion.output.startMultipleMov.dec[1] = 10000;
    eventOut_Motion.output.startMultipleMov.target[0] = 100;
    eventOut_Motion.output.startMultipleMov.target[1] = 200;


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

    // Wait for the motion to complete. Start a blocking wait command, returning only when Axis 1 and Axis 2 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 1;
    axisSel.axis[1] = 2;
    if (const int ret = Wmx3Lib_cm.motion->Wait(&axisSel); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "Wait error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // RemoveEvent
    if (const int ret = Wmx3Lib_EventCtl.RemoveEvent(eventID); ret != 0) {
        char errorString[256]{};
        EventControl::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "RemoveEvent error code is " << ret << ": " << errorString << std::endl;
        return;
    }


