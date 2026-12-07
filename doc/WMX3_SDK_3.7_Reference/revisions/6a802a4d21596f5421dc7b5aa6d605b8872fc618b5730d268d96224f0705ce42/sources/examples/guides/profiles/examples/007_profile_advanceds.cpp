


//In the AdvancedS profile, the acceleration jerk and deceleration jerk will change linearly. The acceleration and acceleration jerk are both 0 at the beginning of the profile, and are continuous throughout the profile. In addition, the acceleration jerk ratio (and deceleration jerk ratio) may be specified to determine the ratio of the time where the acceleration is changing (jerk is nonzero) to the total acceleration time. The acceleration jerk ratio and deceleration jerk ratio must be values between 0 and 1 inclusive. A higher jerk ratio will result in a higher maximum acceleration and lower maximum jerk.
//If the acceleration jerk ratio and deceleration jerk ratio are both 0, the profile becomes identical to the Trapezoidal profile.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
		//jerkAccRatio           Acceleration jerk ratio
		//jerkDecRatio           Deceleration jerk ratio
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 22 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, jerkAccRatio of 0.5,jerkDecRatio of 0.5,starting Velocity of 0,and end Velocity of 0, using a AdvancedS profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::AdvancedS;
    posCommand.axis = 22;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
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
    Wmx3Lib_cm.motion->Wait(22);

