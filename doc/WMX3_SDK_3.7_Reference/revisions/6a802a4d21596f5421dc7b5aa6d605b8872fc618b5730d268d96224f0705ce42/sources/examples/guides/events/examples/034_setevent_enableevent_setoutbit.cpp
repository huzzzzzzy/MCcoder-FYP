


//Write C++ code to set an event that triggers a multi-axis relative position command for Axis 10 and Axis 11 when Output 1.0 equals 1. The target position for Axis 10 is 100 with a velocity of 1000, and the target position for Axis 11 is 200 with a velocity of 1000. The event ID is 0.

    //Axes = [10, 11]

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

    //Starts position commands for which relative target positions are specified for multiple axes.
    eventOut_Motion.outputFunction = CoreMotionEventOutput::CoreMotionEventOutputType::StartMultipleMov;
    eventOut_Motion.output.startMultipleMov.axisCount=2;
    eventOut_Motion.output.startMultipleMov.axis[0] = 10;
    eventOut_Motion.output.startMultipleMov.axis[1] = 11;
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

    // Wait for the motion to complete. Start a blocking wait command, returning only when Axis 10 and Axis 11 become idle.
    AxisSelection axisSel{};
    axisSel.axisCount = 2;
    axisSel.axis[0] = 10;
    axisSel.axis[1] = 11;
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

