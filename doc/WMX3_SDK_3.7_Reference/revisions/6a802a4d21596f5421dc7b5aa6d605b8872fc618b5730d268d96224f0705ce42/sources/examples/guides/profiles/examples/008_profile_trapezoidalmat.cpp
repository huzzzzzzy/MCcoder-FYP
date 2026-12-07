


//The TrapezoidalMAT profile is equivalent to the trapezoidal profile, but is passed through a moving average filter to prevent sudden changes in acceleration. The averaging time of the moving average filter is defined with the movingAverageTimeMilliseconds parameter. This value will be rounded to the closest multiple of the cycle time. Compared to a Trapezoidal profile with identical parameters, the moving average time profile will take this time longer to complete. This profile type is identical to the Trapezoidal profile if the movingAverageTimeMilliseconds is set to 0. The movingAverageTimeMilliseconds is reduced from the specified value if a profile could otherwise not be generated due to a high initial or endVelocity.
   //This profile uses the following profile parameters:
        //Parameter                           Description
        //velocity                            Maximum velocity
        //acc                                 Maximum acceleration
        //dec                                 Maximum deceleration
        //startingVelocity                    Initial velocity
        //endVelocity                         Final velocity
		//movingAverageTimeMilliseconds       Moving average time in milliseconds
   //The example is as follows:
   // move Axis 11 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, moving average time as 50ms,starting Velocity of 0,and end Velocity of 0, using an TrapezoidalMAT profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TrapezoidalMAT;
    posCommand.axis = 11;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
    posCommand.profile.movingAverageTimeMilliseconds = 50;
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
    Wmx3Lib_cm.motion->Wait(11);

