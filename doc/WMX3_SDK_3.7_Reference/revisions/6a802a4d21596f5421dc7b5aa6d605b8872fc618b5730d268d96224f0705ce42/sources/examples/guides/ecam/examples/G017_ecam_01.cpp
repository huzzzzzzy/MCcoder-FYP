wmx3Api::AdvSync::ECAMMasterData master{};
wmx3Api::AdvSync::ECAMSlaveData slave{};
master.axis = masterAxis;
master.numPoints = pointCount;
master.option.source.type =
    wmx3Api::AdvSync::ECAMSourceType::MasterCommandPos;
slave.masterChannel = channel;
slave.axisSelection.axisCount = 1;
slave.axisSelection.axis[0] = slaveAxis;
slave.numPoints = pointCount;
slave.option.type = wmx3Api::AdvSync::ECAMType::Normal;
slave.option.clutch.type = wmx3Api::AdvSync::ECAMClutchType::None;
slave.option.clutch.simpleCatchUpVelocity = catchUpVelocity;
slave.option.clutch.simpleCatchUpAcc = catchUpAcceleration;
for (unsigned int i = 0; i < pointCount; ++i) {
    master.pos[i] = masterPositions[i];
    slave.pos[i] = slavePositions[i];
}
