

// Write C++ code to get the Axis status for Axis 0. Get the axis status of 'Servo On', 'Servo Offline', 'Amp Alarm', 'Amp Alarm Code', 'Master Axis', 'Second Master Axis', 'Pos Cmd', 'Actual Pos', 'Comp Pos Cmd', 'Comp Actual Pos', 'Sync Pos Cmd', 'Sync Actual Pos', 'Encoder Command', 'Encoder Feedback', 'Accumulated Encoder Feedback', 'Velocity Cmd', 'Actual Velocity', 'Velocity Lag', 'Torque Cmd', 'Actual Torque', 'Actual Following Error', 'Compensation / Pitch Error Compensation', 'Compensation / Pitch Error Compensation 2D', 'Compensation / Backlash Compensation', 'Compensation / Total Pos Compensation', 'Axis Supported Function / Pos Feedback Support', 'Axis Supported Function / Pos Command Support', 'Axis Supported Function / Velocity Feedback Support', 'Axis Supported Function / Velocity Command Support', 'Axis Supported Function / Velocity Offset Support', 'Axis Supported Function / Trq Feedback Support', 'Axis Supported Function / Trq Command Support', 'Axis Supported Function / Max Trq Limit Support', 'Axis Supported Function / Positive Trq Limit Support', 'Axis Supported Function / Negative Trq Limit Support', 'Axis Supported Function / Max Motor Speed Support', 'Op State', 'Detail Op State', 'Axis Command Mode', 'Axis Command Mode Feedback', 'Axis Sync Mode', 'Sync Offset', 'Sync Phase Offset', 'Sync Gear Ratio', 'Profile Total Milliseconds', 'Profile Acc Milliseconds', 'Profile Cruise Milliseconds', 'Profile Dec Milliseconds', 'Profile Remaining Milliseconds', 'Profile Completed Milliseconds', 'Profile Target Pos', 'Profile Total Distance', 'Profile Remaining Distance', 'Profile Completed Distance', 'Intpl Velocity', 'Intpl Segment', 'Following Error Alarm', 'Command Ready', 'Waiting for Trigger', 'Motion Paused', 'Motion Complete', 'Exec Superimposed Motion', 'Cmd Acc', 'Acc Flag', 'Dec Flag', 'In Pos', 'In Pos 2', 'In Pos 3', 'In Pos 4', 'In Pos 5', 'Cmd Distribution End', 'Pos Set', 'Delayed Pos Set', 'Cmd Distribution End Delayed Pos Set Diff', 'Positive LS', 'Negative LS', 'Near Positive LS', 'Near Negative LS', 'External Positive LS', 'External Negative LS', 'Positive Soft Limit', 'Negative Soft Limit', 'Home State', 'Home Error', 'Home Offset', 'Home Switch', 'Home Done', 'Home Paused', 'Cmd Pos To Fb Pos Flag', 'Single Turn Counter', 'User Offset', 'User Offset Pos Cmd', 'User Offset Actual Pos', 'User Velocity Offset', 'User Torque Offset', 'Vibration Pos Min', 'Vibration Pos Max', 'Vibration Pos Average', 'Vibration Vel Min', 'Vibration Vel Max', 'Vibration Vel Average', 'Vibration Trq Min', 'Vibration Trq Max', 'Vibration Trq Average' for Axis 0.

const int axis = 0;
CoreMotionStatus coreStatus{};
const int ret = Wmx3Lib_cm.GetStatus(&coreStatus);
if (ret != 0) {
    std::cerr << "GetStatus error code is " << ret << '\n';
    return;
}

// The C++ status is the per-axis entry in the fixed axesStatus array.
const CoreMotionAxisStatus &s = coreStatus.axesStatus[axis];
std::cout << std::boolalpha;
#define PRINT_STATUS(label, value) std::cout << label << " : " << (value) << '\n'
PRINT_STATUS("Servo On", s.servoOn);
PRINT_STATUS("Servo Offline", s.servoOffline);
PRINT_STATUS("Amp Alarm", s.ampAlarm);
PRINT_STATUS("Amp Alarm Code", s.ampAlarmCode);
PRINT_STATUS("Master Axis", s.masterAxis);
PRINT_STATUS("Second Master Axis", s.secondMasterAxis);
PRINT_STATUS("Pos Cmd", s.posCmd);
PRINT_STATUS("Actual Pos", s.actualPos);
PRINT_STATUS("Comp Pos Cmd", s.compPosCmd);
PRINT_STATUS("Comp Actual Pos", s.compActualPos);
PRINT_STATUS("Sync Pos Cmd", s.syncPosCmd);
PRINT_STATUS("Sync Actual Pos", s.syncActualPos);
PRINT_STATUS("Encoder Command", s.encoderCommand);
PRINT_STATUS("Encoder Feedback", s.encoderFeedback);
PRINT_STATUS("Accumulated Encoder Feedback", s.accumulatedEncoderFeedback);
PRINT_STATUS("Velocity Cmd", s.velocityCmd);
PRINT_STATUS("Actual Velocity", s.actualVelocity);
PRINT_STATUS("Velocity Lag", s.velocityLag);
PRINT_STATUS("Torque Cmd", s.torqueCmd);
PRINT_STATUS("Actual Torque", s.actualTorque);
PRINT_STATUS("Actual Following Error", s.actualFollowingError);
PRINT_STATUS("Compensation / Pitch Error Compensation",
             s.compensation.pitchErrorCompensation);
PRINT_STATUS("Compensation / Pitch Error Compensation 2D",
             s.compensation.pitchErrorCompensation2D);
PRINT_STATUS("Compensation / Backlash Compensation",
             s.compensation.backlashCompensation);
PRINT_STATUS("Compensation / Total Pos Compensation",
             s.compensation.totalPosCompensation);
PRINT_STATUS("Axis Supported Function / Pos Feedback Support",
             s.axisSupportedFunction.posFeedbackSupport);
PRINT_STATUS("Axis Supported Function / Pos Command Support",
             s.axisSupportedFunction.posCommandSupport);
PRINT_STATUS("Axis Supported Function / Velocity Feedback Support",
             s.axisSupportedFunction.velocityFeedbackSupport);
PRINT_STATUS("Axis Supported Function / Velocity Command Support",
             s.axisSupportedFunction.velocityCommandSupport);
PRINT_STATUS("Axis Supported Function / Velocity Offset Support",
             s.axisSupportedFunction.velocityOffsetSupport);
PRINT_STATUS("Axis Supported Function / Trq Feedback Support",
             s.axisSupportedFunction.trqFeedbackSupport);
PRINT_STATUS("Axis Supported Function / Trq Command Support",
             s.axisSupportedFunction.trqCommandSupport);
PRINT_STATUS("Axis Supported Function / Max Trq Limit Support",
             s.axisSupportedFunction.maxTrqLimitSupport);
PRINT_STATUS("Axis Supported Function / Positive Trq Limit Support",
             s.axisSupportedFunction.positiveTrqLimitSupport);
PRINT_STATUS("Axis Supported Function / Negative Trq Limit Support",
             s.axisSupportedFunction.negativeTrqLimitSupport);
PRINT_STATUS("Axis Supported Function / Max Motor Speed Support",
             s.axisSupportedFunction.maxMotorSpeedSupport);
PRINT_STATUS("Op State", static_cast<int>(s.opState));
PRINT_STATUS("Detail Op State", static_cast<int>(s.detailOpState));
PRINT_STATUS("Axis Command Mode", static_cast<int>(s.axisCommandMode));
PRINT_STATUS("Axis Command Mode Feedback",
             static_cast<int>(s.axisCommandModeFeedback));
PRINT_STATUS("Axis Sync Mode", static_cast<int>(s.axisSyncMode));
PRINT_STATUS("Sync Offset", s.syncOffset);
PRINT_STATUS("Sync Phase Offset", s.syncPhaseOffset);
PRINT_STATUS("Sync Gear Ratio", s.syncGearRatio);
PRINT_STATUS("Profile Total Milliseconds", s.profileTotalMilliseconds);
PRINT_STATUS("Profile Acc Milliseconds", s.profileAccMilliseconds);
PRINT_STATUS("Profile Cruise Milliseconds", s.profileCruiseMilliseconds);
PRINT_STATUS("Profile Dec Milliseconds", s.profileDecMilliseconds);
PRINT_STATUS("Profile Remaining Milliseconds", s.profileRemainingMilliseconds);
PRINT_STATUS("Profile Completed Milliseconds", s.profileCompletedMilliseconds);
PRINT_STATUS("Profile Target Pos", s.profileTargetPos);
PRINT_STATUS("Profile Total Distance", s.profileTotalDistance);
PRINT_STATUS("Profile Remaining Distance", s.profileRemainingDistance);
PRINT_STATUS("Profile Completed Distance", s.profileCompletedDistance);
PRINT_STATUS("Intpl Velocity", s.intplVelocity);
PRINT_STATUS("Intpl Segment", s.intplSegment);
PRINT_STATUS("Following Error Alarm", s.followingErrorAlarm);
PRINT_STATUS("Command Ready", s.commandReady);
PRINT_STATUS("Waiting for Trigger", s.waitingForTrigger);
PRINT_STATUS("Motion Paused", s.motionPaused);
PRINT_STATUS("Motion Complete", s.motionComplete);
PRINT_STATUS("Exec Superimposed Motion", s.execSuperimposedMotion);
PRINT_STATUS("Cmd Acc", s.cmdAcc);
PRINT_STATUS("Acc Flag", s.accFlag);
PRINT_STATUS("Dec Flag", s.decFlag);
PRINT_STATUS("In Pos", s.inPos);
PRINT_STATUS("In Pos 2", s.inPos2);
PRINT_STATUS("In Pos 3", s.inPos3);
PRINT_STATUS("In Pos 4", s.inPos4);
PRINT_STATUS("In Pos 5", s.inPos5);
PRINT_STATUS("Cmd Distribution End", s.cmdDistributionEnd);
PRINT_STATUS("Pos Set", s.posSet);
PRINT_STATUS("Delayed Pos Set", s.delayedPosSet);
PRINT_STATUS("Cmd Distribution End Delayed Pos Set Diff",
             s.cmdDistributionEndDelayedPosSetDiff);
PRINT_STATUS("Positive LS", s.positiveLS);
PRINT_STATUS("Negative LS", s.negativeLS);
PRINT_STATUS("Near Positive LS", s.nearPositiveLS);
PRINT_STATUS("Near Negative LS", s.nearNegativeLS);
PRINT_STATUS("External Positive LS", s.externalPositiveLS);
PRINT_STATUS("External Negative LS", s.externalNegativeLS);
PRINT_STATUS("Positive Soft Limit", s.positiveSoftLimit);
PRINT_STATUS("Negative Soft Limit", s.negativeSoftLimit);
PRINT_STATUS("Home State", static_cast<int>(s.homeState));
PRINT_STATUS("Home Error", static_cast<int>(s.homeError));
PRINT_STATUS("Home Offset", s.homeOffset);
PRINT_STATUS("Home Switch", s.homeSwitch);
PRINT_STATUS("Home Done", s.homeDone);
PRINT_STATUS("Home Paused", s.homePaused);
PRINT_STATUS("Cmd Pos To Fb Pos Flag", s.cmdPosToFbPosFlag);
PRINT_STATUS("Single Turn Counter", s.singleTurnCounter);
PRINT_STATUS("User Offset", s.userOffset);
PRINT_STATUS("User Offset Pos Cmd", s.userOffsetPosCmd);
PRINT_STATUS("User Offset Actual Pos", s.userOffsetActualPos);
PRINT_STATUS("User Velocity Offset", s.userVelocityOffset);
PRINT_STATUS("User Torque Offset", s.userTorqueOffset);
PRINT_STATUS("Vibration Pos Min", s.vibrationPosMin);
PRINT_STATUS("Vibration Pos Max", s.vibrationPosMax);
PRINT_STATUS("Vibration Pos Average", s.vibrationPosAvg);
PRINT_STATUS("Vibration Vel Min", s.vibrationVelMin);
PRINT_STATUS("Vibration Vel Max", s.vibrationVelMax);
PRINT_STATUS("Vibration Vel Average", s.vibrationVelAvg);
PRINT_STATUS("Vibration Trq Min", s.vibrationTrqMin);
PRINT_STATUS("Vibration Trq Max", s.vibrationTrqMax);
PRINT_STATUS("Vibration Trq Average", s.vibrationTrqAvg);
#undef PRINT_STATUS

