


//Write C++ code to set an event that triggers a multi-axis absolute position linear interpolation motion command for Axis 20 and Axis 21 when Output 1.0 equals 1. The target position is (100, 200) and the velocity is 1000.The event ID is 0.

    //Axes = [20, 21]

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

    //Starts a linear interpolation command for which absolute target positions are specified.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::LinearIntplPos;
    eventOut_Motion.output.linearIntplPos.axisCount=2;
    eventOut_Motion.output.linearIntplPos.axis[0] = 20;
    eventOut_Motion.output.linearIntplPos.axis[1] = 21;
    eventOut_Motion.output.linearIntplPos.type = ProfileType::Trapezoidal;
    eventOut_Motion.output.linearIntplPos.velocity = 1000;
    eventOut_Motion.output.linearIntplPos.acc = 10000;
    eventOut_Motion.output.linearIntplPos.dec = 10000;
    eventOut_Motion.output.linearIntplPos.target[0] = 100;
    eventOut_Motion.output.linearIntplPos.target[1] = 200;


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

    // Wait for the motion to complete. Start a blocking wait command, returning only when Axis 20 and Axis 21 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 20;
    axisSel.axis[1] = 21;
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

