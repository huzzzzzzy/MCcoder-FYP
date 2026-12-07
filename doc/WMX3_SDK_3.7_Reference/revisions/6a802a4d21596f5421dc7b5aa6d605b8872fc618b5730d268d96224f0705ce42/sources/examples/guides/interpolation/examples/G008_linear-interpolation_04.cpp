Motion::LinearIntplCommand lin;
Trigger trig;

lin.axisCount = 2;
lin.axis[0] = 0;
lin.axis[1] = 1;

lin.profile.type = ProfileType::Trapezoidal;

lin.target[0] = 30000;
lin.target[1] = 10000;

lin.maxVelocity[0] = 16000;
lin.maxVelocity[1] = 5000;

lin.maxAcc[0] = 10000;
lin.maxAcc[1] = 10000;

lin.maxDec[0] = 10000;
lin.maxDec[1] = 10000;

wmxlib_CoreMotion->motion->StartLinearIntplPos(&lin);
