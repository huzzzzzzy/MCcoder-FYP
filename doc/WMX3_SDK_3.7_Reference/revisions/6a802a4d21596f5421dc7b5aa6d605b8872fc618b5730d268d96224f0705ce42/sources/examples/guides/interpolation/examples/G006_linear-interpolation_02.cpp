Motion::LinearIntplCommand lin;

lin.axisCount = 2;
lin.axis[0] = 0;
lin.axis[1] = 1;

lin.profile.type = ProfileType::Trapezoidal;
lin.profile.velocity = 10000;
lin.profile.acc = 10000;
lin.profile.dec = 10000;

lin.target[0] = 30000;
lin.target[1] = 10000;

lin.maxVelocity[0] = 6000;

wmxlib_CoreMotion->motion->StartLinearIntplPos(&lin);
