

// Write C++ code to set the Flight Recorder parameters for Axis 0. Set‘Enable Flight Recorder’to TRUE,‘Flight Recorder Time Stamp’to FALSE,‘Collect Axis Flight Recorder Data’to TRUE,‘Trigger Flight Recorder On Amp Alarm’to TRUE.

const int axis = 0;
Config::FlightRecorderParam flightRecorderParam{};
int ret = Wmx3Lib_cm.config->GetFlightRecorderParam(&flightRecorderParam);
if (ret != 0) {
    std::cerr << "GetFlightRecorderParam error code is " << ret << '\n';
    return;
}

flightRecorderParam.enableFlightRecorder = true;
// Source correction: the prompt requires the time stamp to be disabled.
flightRecorderParam.flightRecorderTimeStamp = false;
flightRecorderParam.collectAxisFlightRecorderData[axis] = true;
flightRecorderParam.triggerFlightRecorderOnAmpAlarm = true;

Config::FlightRecorderParam flightRecorderParamError{};
ret = Wmx3Lib_cm.config->SetFlightRecorderParam(
    &flightRecorderParam, &flightRecorderParamError);
if (ret != 0) {
    std::cerr << "SetFlightRecorderParam error code is " << ret << '\n';
    return;
}

