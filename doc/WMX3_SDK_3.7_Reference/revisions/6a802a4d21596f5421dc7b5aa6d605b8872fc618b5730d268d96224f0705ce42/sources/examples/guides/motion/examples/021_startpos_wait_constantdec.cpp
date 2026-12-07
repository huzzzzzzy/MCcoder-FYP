


//In the ConstantDec profile, velocity, acceleration, and deceleration are not specified, and the profile is calculated from the startingVelocity, endVelocity, and target position.
//The axis decelerates at a constant deceleration from the startingVelocity to the endVelocity (or constant acceleration if the endVelocity is greater than the startingVelocity). The axis will be at the target position when it reaches the endVelocity.
//The minimum value for the deceleration (or acceleration) is 0.000001 user unit / sec^2. If the startingVelocity and endVelocity are close or the target position is far, and the calculated deceleration (or acceleration) is less than the minimum value, the deceleration (or acceleration) is set to the minimum value. In this case, after reaching the endVelocity, the axis will continue to move at the endVelocity until it reaches the target position.
//When this profile is used for an override command, the startingVelocity can be set to the velocity at the time of the override by specifying 0 for the startingVelocity. The specification when 0 is specified for the startingVelocity is the same as other profiles.
//The constant deceleration profile is incompatible with jog or velocity commands.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //startingVelocity      Initial velocity
        //endVelocity           Final velocity
   //The example is as follows:
   // move Axis 7 to the position 10 at starting Velocity of 10000,and end Velocity of 2000, using a ConstantDec profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::ConstantDec;
    posCommand.axis = 7;
    posCommand.target = 10;
	posCommand.profile.startingVelocity = 10000;
	posCommand.profile.endVelocity = 2000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(7);

