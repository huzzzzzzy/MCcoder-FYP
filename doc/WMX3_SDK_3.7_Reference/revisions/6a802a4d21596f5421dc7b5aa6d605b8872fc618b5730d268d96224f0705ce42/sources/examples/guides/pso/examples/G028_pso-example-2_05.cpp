EventControl::ComparatorSource src;
EventControl::PSOOutput out;
double point[3];
Motion::PosCommand pos;

src.axis = 0;
src.sourceType = EventControl::ComparatorSourceType::PosCommand;

out.outputType = EventControl::PSOOutputType::IOOutput;
out.byteAddress = 0;
out.bitAddress = 0;
out.invert = 0;

point[0] = 2000;
point[1] = 4000;
point[2] = 6000;

pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 1000;
pos.profile.acc = 1000;
pos.profile.dec = 1000;
pos.target = 8000;

wmxlib_EventControl->SetPSOConfig(1, EventControl::ComparisonType::Equal, &src, &out, 0);
out.bitAddress = 1;
wmxlib_EventControl->SetPSOConfig(2, EventControl::ComparisonType::PositiveDirection, &src, &out, 0);
out.bitAddress = 2;
wmxlib_EventControl->SetPSOConfig(3, EventControl::ComparisonType::NegativeDirection, &src, &out, 0);
wmxlib_EventControl->SetPSOMultipleData(1, 3, point);
wmxlib_EventControl->SetPSOMultipleData(2, 3, point);
wmxlib_EventControl->SetPSOMultipleData(3, 3, point);
wmxlib_EventControl->StartPSO(1);
wmxlib_EventControl->StartPSO(2);
wmxlib_EventControl->StartPSO(3);
wmxlib_CoreMotion->motion->StartPos(&pos);
