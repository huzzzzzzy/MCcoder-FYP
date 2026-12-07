

// Write C++ code to set the Alarm parameters for Axis 0. Set‘Following Error Stopped’to 0,‘Following Error Moving’to 0, ‘Following Error Type ’to NoAction,‘Velocity Following Error Stopped’to 0, ‘Velocity Following Error Stopped Milliseconds ’to 0,‘Velocity Following Error Moving’to 0,‘Velocity Following Error Moving Milliseconds ’to 0,‘Velocity Following Error Type’to NoAction,‘Servo Off During Amp Alarm’to TRUE,‘Servo On Following Error’to 0.

const int axis = 0;
Config::AlarmParam alarmParam{};
int ret = Wmx3Lib_cm.config->GetAlarmParam(axis, &alarmParam);
if (ret != 0) {
    std::cerr << "GetAlarmParam error code is " << ret << '\n';
    return;
}

alarmParam.followingErrorStopped = 0;
alarmParam.followingErrorMoving = 0;
alarmParam.followingErrorType = Config::FollowingErrorAlarmType::NoAction;
alarmParam.velocityFollowingErrorStopped = 0;
alarmParam.velocityFollowingErrorStoppedMilliseconds = 0;
alarmParam.velocityFollowingErrorMoving = 0;
alarmParam.velocityFollowingErrorMovingMilliseconds = 0;
alarmParam.velocityFollowingErrorType = Config::VelocityFollowingErrorAlarmType::NoAction;
alarmParam.servoOffDuringAmpAlarm = true;
// Source correction: retain the requested value instead of the copied 10000.
alarmParam.servoOnFollowingError = 0;

Config::AlarmParam alarmParamError{};
ret = Wmx3Lib_cm.config->SetAlarmParam(axis, &alarmParam, &alarmParamError);
if (ret != 0) {
    std::cerr << "SetAlarmParam error code is " << ret << '\n';
    return;
}

