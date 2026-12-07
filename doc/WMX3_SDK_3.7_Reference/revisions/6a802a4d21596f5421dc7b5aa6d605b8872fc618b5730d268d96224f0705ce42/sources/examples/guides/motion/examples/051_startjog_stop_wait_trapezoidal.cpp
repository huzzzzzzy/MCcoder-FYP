


// Write C++ code to Jog Axis 2 for 1.5s with 160 velocity, then start an absolute position command to position 10 with 1000 velocity.
// Jog Axis 2 for 1.5s with 160 velocity, then move to 10 with velocity 1000.
    // Axes = [2]

    Motion::JogCommand jogCommand{};
    jogCommand.profile.type = ProfileType::Trapezoidal;
    jogCommand.axis = 2;
    jogCommand.profile.velocity = 160;
    jogCommand.profile.acc = 10000;
    jogCommand.profile.dec = 10000;

    // Rotate the motor at the specified speed.
    if (const int ret = Wmx3Lib_cm.motion->StartJog(&jogCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartJog error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    //Jogging for 1.5 seconds
    std::this_thread::sleep_for(std::chrono::milliseconds(1500));
    
    Wmx3Lib_cm.motion->Stop(2);

    Wmx3Lib_cm.motion->Wait(2);
    
    // Create a command value of target as 10.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::Trapezoidal;
    posCommand.axis = 2;
    posCommand.target = 10;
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
    Wmx3Lib_cm.motion->Wait(2);



