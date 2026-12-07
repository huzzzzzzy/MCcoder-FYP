


//The JerkRatio profile can be thought of as a profile type that is partway between the Trapezoidal and S-Curve profile types. The acceleration jerk ratio determines the shape of the acceleration curve, and is defined as the ratio of the time where the acceleration is changing (jerk is nonzero) to the total acceleration time. The deceleration jerk ratio similarly determines the shape of the deceleration curve. The acceleration jerk ratio and deceleration jerk ratio must be values between 0 and 1 inclusive.
//If the acceleration jerk ratio and deceleration jerk ratio are both 0, the profile becomes identical to the Trapezoidal profile. If the acceleration jerk ratio and deceleration jerk ratio are both 1, the profile becomes identical to the S-Curve profile.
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
   // move Axis 4 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, jerkAccRatio of 0.5,jerkDecRatio of 0.5,starting Velocity of 0,and end Velocity of 0, using a JerkRatio profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::JerkRatio;
    posCommand.axis = 4;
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
    Wmx3Lib_cm.motion->Wait(4);

