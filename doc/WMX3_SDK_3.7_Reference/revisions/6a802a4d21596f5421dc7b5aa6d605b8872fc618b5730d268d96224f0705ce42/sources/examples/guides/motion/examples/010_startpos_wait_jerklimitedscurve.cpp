


//In the JerkLimitedSCurve profile, the acceleration curve of the profile is divided into two equal parts. In each half, the acceleration increases or decreases at a constant rate such that the specified acceleration and acceleration jerk limits are not exceeded. The deceleration curve is also generated similarly with the specified deceleration and deceleration jerk limits.
//The differences between this profile and the S-Curve profile are that the acceleration jerk and deceleration jerk are specified, and that the acceleration and deceleration are specified as a limit instead of an average value.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
		//jerkAcc                Maximum acceleration jerk
		//jerkDec                Maximum deceleration jerk
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 44 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, jerkAcc of 1000,jerkDec of 1000,starting Velocity of 0,and end Velocity of 0, using a JerkLimitedSCurve profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::JerkLimitedSCurve;
    posCommand.axis = 44;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.jerkAcc = 1000;
    posCommand.profile.jerkDec = 1000;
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
    Wmx3Lib_cm.motion->Wait(44);

