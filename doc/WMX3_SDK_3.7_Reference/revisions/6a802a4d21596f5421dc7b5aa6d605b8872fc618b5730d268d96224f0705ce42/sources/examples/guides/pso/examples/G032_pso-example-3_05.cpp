EventControl::ComparatorSource src;
EventControl::PSOOutput out;
Motion::PosCommand pos;

src.axis = 0;
src.sourceType = EventControl::ComparatorSourceType::PosCommand;

out.outputType = EventControl::PSOOutputType::IOOutput;
out.byteAddress = 0;
out.bitAddress = 0;
out.invert = 0;

pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 500;
pos.profile.acc = 500;
pos.profile.dec = 500;
pos.target = 5000;

wmxlib_EventControl->SetPSOConfig(0, EventControl::ComparisonType::Equal, &src, &out, 0);
out.bitAddress = 1;
wmxlib_EventControl->SetPSOConfig(1, EventControl::ComparisonType::LessThan, &src, &out, 0);
out.bitAddress = 2;
wmxlib_EventControl->SetPSOConfig(2, EventControl::ComparisonType::MoreThan, &src, &out, 0);
wmxlib_EventControl->SetPSOIntervalData(0, 0, 4000, 1000);
wmxlib_EventControl->SetPSOIntervalData(1, 0, 4000, 1000);
wmxlib_EventControl->SetPSOIntervalData(2, 0, 4000, 1000);
wmxlib_EventControl->StartPSO(0);
wmxlib_EventControl->StartPSO(1);
wmxlib_EventControl->StartPSO(2);
wmxlib_CoreMotion->motion->StartPos(&pos);
