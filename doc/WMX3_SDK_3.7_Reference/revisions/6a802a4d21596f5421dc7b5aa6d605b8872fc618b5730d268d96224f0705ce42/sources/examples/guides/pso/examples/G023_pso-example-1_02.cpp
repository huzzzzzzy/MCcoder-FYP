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

point[0] = 1000;
point[1] = 2000;
point[2] = 3000;

pos.axis = 0;
pos.profile.type = ProfileType::Trapezoidal;
pos.profile.velocity = 500;
pos.profile.acc = 500;
pos.profile.dec = 500;
pos.target = 4000;

wmxlib_EventControl->SetPSOConfig(0, EventControl::ComparisonType::LessThan, &src, &out, 0);
wmxlib_EventControl->SetPSOMultipleData(0, 3, point);
wmxlib_EventControl->StartPSO(0);
wmxlib_CoreMotion->motion->StartPos(&pos);
