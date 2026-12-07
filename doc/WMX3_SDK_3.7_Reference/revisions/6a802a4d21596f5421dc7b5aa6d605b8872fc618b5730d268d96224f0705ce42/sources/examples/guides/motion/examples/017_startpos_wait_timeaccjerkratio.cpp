


//The TimeAccJerkRatio profile is identical to the Jerk Ratio profile, except the acceleration and deceleration are specified in units of time instead of user units per second^2.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //accTimeMilliseconds    accTimeMillisecondsin milliseconds
        //decTimeMilliseconds    decTimeMilliseconds in milliseconds
		//jerkAccRatio           Acceleration jerk ratio
		//jerkDecRatio           Deceleration jerk ratio
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 9 to the position 10 at a speed of 1000 , accTimeMilliseconds of 50ms,decTimeMilliseconds of 50ms,jerkAccRatio of 0.5,jerkDecRatio of 0.5,starting Velocity of 0,and end Velocity of 0, using a TimeAccJerkRatio profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TimeAccJerkRatio;
    posCommand.axis = 9;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.accTimeMilliseconds = 50;
    posCommand.profile.decTimeMilliseconds = 50;
	posCommand.profile.jerkAccRatio = 0.5;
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
    Wmx3Lib_cm.motion->Wait(9);

