wmx3Api::Motion::PosCommand pos;

wmxlib_ApiBuffer->StartRecordBufferChannel(0);

//Add a position command to the API buffer
pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 10000;
pos.profile.acc = 10000;
pos.profile.dec = 10000;
pos.target = 10000;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Wait for axis 0 position command to finish
wmxlib_ApiBuffer->Wait(0);

//Add another position command to the API buffer
pos.axis = 1;
wmxlib_CoreMotion->motion->StartMov(&pos);

//Wait for axis 1 position command to finish
wmxlib_ApiBuffer->Wait(1);

//Add a third position command to the API buffer
pos.axis = 2;
wmxlib_CoreMotion->motion->StartMov(&pos);

wmxlib_ApiBuffer->EndRecordBufferChannel();

wmxlib_ApiBuffer->Execute(0);
