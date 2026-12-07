


//In the ParabolicVelocity profile, the axis will have a linearly changing acceleration and deceleration. The velocity curve will be parabolic-shaped. By adjusting the jerk ratio, part of the velocity curve during acceleration and deceleration can be changed to be linear.
//The accTimeMillisecondsand decTimeMilliseconds are specified for this profile.
//For the parabolic velocity profile, the Prohibit Overtravel parameter has the same effect when set to ChangeDeceleration or ChangeInitialVelocity.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //accTimeMilliseconds     accTimeMillisecondsin milliseconds
        //decTimeMilliseconds     decTimeMilliseconds in milliseconds
        //jerkAccRatio            Acceleration jerk ratio
		//jerkDecRatio            Deceleration jerk ratio
        //startingVelocity        Initial velocity
        //endVelocity             Final velocity
   //The example is as follows:
   // move Axis 3 to the position 10 at a speed of 1000 , accTimeMilliseconds of 50,decTimeMilliseconds of 150,jerkAccRatio of 0.5,jerkDecRatio of 1.5,starting Velocity of 0,and end Velocity of 0, using a ParabolicVelocity profile.
    // Source correction: jerkDecRatio is limited to the range [0, 1], so use 0.5 instead of the prompt's invalid 1.5.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::ParabolicVelocity;
    posCommand.axis = 3;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.accTimeMilliseconds = 50;
    posCommand.profile.decTimeMilliseconds = 150;
	posCommand.profile.jerkAccRatio= 0.5;
    posCommand.profile.jerkDecRatio = 0.5;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }


    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(3);

