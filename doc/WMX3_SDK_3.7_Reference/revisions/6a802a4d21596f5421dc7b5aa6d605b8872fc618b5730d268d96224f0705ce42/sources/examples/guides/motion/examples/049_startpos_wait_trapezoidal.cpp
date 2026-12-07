







// Write C++ code to move Axis 0 to 180 with velocity 1000.
// Write C++ code to start an absolute position command of Axis 0 to position 180 with 1000 velocity.

    // Axes = [0]
    // Start an absolute position command of Axis 0 to position 180 with 1000 velocity.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 0;
    posCommand.target = 180;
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



