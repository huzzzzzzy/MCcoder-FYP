


//In the SCurve profile, the acceleration curve of the profile is divided into two equal parts. In the first half, the acceleration increases at a constant rate. In the second half, the acceleration decreases at a constant rate. This generates a smooth "S" shaped acceleration curve. The deceleration curve is generated similarly.
//Compared to the Trapezoidal profile, if the accTimeMillisecondsis kept the same, the maximum acceleration will be twice as large. 
 //This profile uses the following profile parameters:
        //Parameter              Description
        //velocity               Maximum velocity
        //acc                    Maximum acceleration
        //dec                    Maximum deceleration
        //startingVelocity       Initial velocity
        //endVelocity            Final velocity
   //The example is as follows:
   // move Axis 3 to the position 10 at a speed of 1000 , acceleration of 10000,deceleration of 10000, starting Velocity of 0,and end Velocity of 0, using an SCurve profile.
    Motion::PosCommand posCommand{};
    posCommand.profile.type = ProfileType::SCurve;
    posCommand.axis = 3;
    posCommand.target = 10;
    posCommand.profile.velocity = 1000;
    posCommand.profile.acc = 10000;
    posCommand.profile.dec = 10000;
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

