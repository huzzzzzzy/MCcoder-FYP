


//In the TwoVelocitySCurve  profile, the acceleration curve of the profile is divided into two equal parts. In the first half, the acceleration increases at a constant rate. In the second half, the acceleration decreases at a constant rate. This generates a smooth "S" shaped acceleration curve. After the axis accelerates to the profile velocity, the axis accelerates at a constant intermediate acceleration rate until it reaches the second velocity. After reaching the second velocity, the axis decelerates with a "S" shaped deceleration curve generated similarly as the acceleration curve.
//The intermediate acceleration used to accelerate from the first velocity to the secondVelocityis calculated automatically. The intermediate acceleration can never exceed the specified profile acceleration. If the target position is too close to reach the secondVelocitywith the given acceleration and deceleration, the axis will start decelerating before reaching the second velocity.
//The first velocity must be smaller than the second velocity. If the first velocity is greater than the second velocity, it will be set equal to the second velocity.
//Two-velocity profiles are incompatible with jog or velocity commands.
   //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
		//secondVelocity         Second target velocity
   //The example is as follows:
   // move Axis 29 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000,starting Velocity of 0,secondVelocity of 5000,and end Velocity of 0, using a TwoVelocitySCurve profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::TwoVelocitySCurve;
    posCommand.axis = 29;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
	posCommand.profile.startingVelocity = 0;
	posCommand.profile.endVelocity = 0;
	posCommand.profile.secondVelocity = 5000;

    // Execute command to move from current position to specified absolute position.
    if (const int ret = Wmx3Lib_cm.motion->StartPos(&posCommand); ret != 0) {
        char errorString[256]{};
        CoreMotion::ErrorToString(ret, errorString, sizeof(errorString));
        std::cerr << "StartPos error code is " << ret << ": " << errorString << std::endl;
        return;
    }

    // Wait until the axis moves to the target position and stops.
    Wmx3Lib_cm.motion->Wait(29);

