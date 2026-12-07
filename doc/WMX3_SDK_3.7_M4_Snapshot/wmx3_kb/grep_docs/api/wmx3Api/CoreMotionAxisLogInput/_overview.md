# wmx3Api::CoreMotionAxisLogInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionAxisLogInput
- CoreMotionAxisLogInput
- servoOn
- servoOffline
- ampAlarm
- ampAlarmCode
- followingErrorAlarm
- commandPos
- feedbackPos
- compCommandPos
- compFeedbackPos
- encoderCommandPos
- encoderFeedbackPos
- commandVelocity
- feedbackVelocity
- encoderCommandVelocity
- encoderFeedbackVelocity
- commandTrq
- feedbackTrq
- encoderCommandTrq
- encoderFeedbackTrq
- followingError
- homeOffset
- homeSwitch
- homeDone
- homeState
- inPosFlag
- inPosFlag2
- inPosFlag3
- inPosFlag4
- inPosFlag5
- commandDistributionEndFlag
- posSetFlag
- delayedPosSetFlag
- positiveLS
- negativeLS
- nearPositiveLS
- nearNegativeLS
- externalPositiveLS
- externalNegativeLS
- positiveSoftLimit
- negativeSoftLimit
- opState
- detailOpState
- userOffsetCommandPos
- userOffsetFeedbackPos
- axisCommandMode
- axisCommandModeFeedback

Source pages:
- classwmx3_api_1_1_core_motion_axis_log_input.html
- classwmx3_api_1_1_core_motion_axis_log_input.html
- classwmx3_api_1_1_core_motion_axis_log_input.html

Qualified members:
- wmx3Api::CoreMotionAxisLogInput::servoOn :: unsigned char servoOn
- wmx3Api::CoreMotionAxisLogInput::servoOffline :: unsigned char servoOffline
- wmx3Api::CoreMotionAxisLogInput::ampAlarm :: unsigned char ampAlarm
- wmx3Api::CoreMotionAxisLogInput::ampAlarmCode :: unsigned char ampAlarmCode
- wmx3Api::CoreMotionAxisLogInput::followingErrorAlarm :: unsigned char followingErrorAlarm
- wmx3Api::CoreMotionAxisLogInput::commandPos :: unsigned char commandPos
- wmx3Api::CoreMotionAxisLogInput::feedbackPos :: unsigned char feedbackPos
- wmx3Api::CoreMotionAxisLogInput::compCommandPos :: unsigned char compCommandPos
- wmx3Api::CoreMotionAxisLogInput::compFeedbackPos :: unsigned char compFeedbackPos
- wmx3Api::CoreMotionAxisLogInput::encoderCommandPos :: unsigned char encoderCommandPos
- wmx3Api::CoreMotionAxisLogInput::encoderFeedbackPos :: unsigned char encoderFeedbackPos
- wmx3Api::CoreMotionAxisLogInput::commandVelocity :: unsigned char commandVelocity
- wmx3Api::CoreMotionAxisLogInput::feedbackVelocity :: unsigned char feedbackVelocity
- wmx3Api::CoreMotionAxisLogInput::encoderCommandVelocity :: unsigned char encoderCommandVelocity
- wmx3Api::CoreMotionAxisLogInput::encoderFeedbackVelocity :: unsigned char encoderFeedbackVelocity
- wmx3Api::CoreMotionAxisLogInput::commandTrq :: unsigned char commandTrq
- wmx3Api::CoreMotionAxisLogInput::feedbackTrq :: unsigned char feedbackTrq
- wmx3Api::CoreMotionAxisLogInput::encoderCommandTrq :: unsigned char encoderCommandTrq
- wmx3Api::CoreMotionAxisLogInput::encoderFeedbackTrq :: unsigned char encoderFeedbackTrq
- wmx3Api::CoreMotionAxisLogInput::followingError :: unsigned char followingError
- wmx3Api::CoreMotionAxisLogInput::homeOffset :: unsigned char homeOffset
- wmx3Api::CoreMotionAxisLogInput::homeSwitch :: unsigned char homeSwitch
- wmx3Api::CoreMotionAxisLogInput::homeDone :: unsigned char homeDone
- wmx3Api::CoreMotionAxisLogInput::homeState :: unsigned char homeState
- wmx3Api::CoreMotionAxisLogInput::inPosFlag :: unsigned char inPosFlag
- wmx3Api::CoreMotionAxisLogInput::inPosFlag2 :: unsigned char inPosFlag2
- wmx3Api::CoreMotionAxisLogInput::inPosFlag3 :: unsigned char inPosFlag3
- wmx3Api::CoreMotionAxisLogInput::inPosFlag4 :: unsigned char inPosFlag4
- wmx3Api::CoreMotionAxisLogInput::inPosFlag5 :: unsigned char inPosFlag5
- wmx3Api::CoreMotionAxisLogInput::commandDistributionEndFlag :: unsigned char commandDistributionEndFlag
- wmx3Api::CoreMotionAxisLogInput::posSetFlag :: unsigned char posSetFlag
- wmx3Api::CoreMotionAxisLogInput::delayedPosSetFlag :: unsigned char delayedPosSetFlag
- wmx3Api::CoreMotionAxisLogInput::positiveLS :: unsigned char positiveLS
- wmx3Api::CoreMotionAxisLogInput::negativeLS :: unsigned char negativeLS
- wmx3Api::CoreMotionAxisLogInput::nearPositiveLS :: unsigned char nearPositiveLS
- wmx3Api::CoreMotionAxisLogInput::nearNegativeLS :: unsigned char nearNegativeLS
- wmx3Api::CoreMotionAxisLogInput::externalPositiveLS :: unsigned char externalPositiveLS
- wmx3Api::CoreMotionAxisLogInput::externalNegativeLS :: unsigned char externalNegativeLS
- wmx3Api::CoreMotionAxisLogInput::positiveSoftLimit :: unsigned char positiveSoftLimit
- wmx3Api::CoreMotionAxisLogInput::negativeSoftLimit :: unsigned char negativeSoftLimit
- wmx3Api::CoreMotionAxisLogInput::opState :: unsigned char opState
- wmx3Api::CoreMotionAxisLogInput::detailOpState :: unsigned char detailOpState
- wmx3Api::CoreMotionAxisLogInput::userOffsetCommandPos :: unsigned char userOffsetCommandPos
- wmx3Api::CoreMotionAxisLogInput::userOffsetFeedbackPos :: unsigned char userOffsetFeedbackPos
- wmx3Api::CoreMotionAxisLogInput::axisCommandMode :: unsigned char axisCommandMode
- wmx3Api::CoreMotionAxisLogInput::axisCommandModeFeedback :: unsigned char axisCommandModeFeedback

## Overview

This class contains the types of log data that may be collected for each axis by the CoreMotion module.

## Data members

Part: 1/2

Data member: unsigned char servoOn
Description: If this value is set to 1, the Servo On status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char servoOffline
Description: If this value is set to 1, the Servo Offline status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char ampAlarm
Description: If set to 1, the Amp Alarm will be collected. If set to 0, this data will not be collected.

Data member: unsigned char ampAlarmCode
Description: If set to 1, the Amp Alarm Code will be collected. If set to 0, this data will not be collected.

Data member: unsigned char followingErrorAlarm
Description: If set to 1, the Following Error Alarm will be collected. If set to 0, this data will not be collected.

Data member: unsigned char commandPos
Description: If this value is set to 1, the Pos Cmd status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char feedbackPos
Description: If this value is set to 1, the Actual Pos status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char compCommandPos
Description: If this value is set to 1, the Comp Pos Cmd status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char compFeedbackPos
Description: If this value is set to 1, the Comp Actual Pos status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char encoderCommandPos
Description: If this value is set to 1, the Encoder Command status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char encoderFeedbackPos
Description: If this value is set to 1, the Encoder Feedback status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char commandVelocity
Description: If this value is set to 1, the Velocity Cmd status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char feedbackVelocity
Description: If this value is set to 1, the Actual Velocity status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char encoderCommandVelocity
Description: If this value is set to 1, the 32-bit integer velocity command that is sent to the servo is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char encoderFeedbackVelocity
Description: If this value is set to 1, the 32-bit integer velocity feedback that is received from the servo is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char commandTrq
Description: If this value is set to 1, the Torque Cmd status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char feedbackTrq
Description: If this value is set to 1, the Actual Torque status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char encoderCommandTrq
Description: If this value is set to 1, the 32-bit integer torque command that is sent to the servo is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char encoderFeedbackTrq
Description: If this value is set to 1, the 32-bit integer torque feedback that is received from the servo is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char followingError
Description: If this value is set to 1, the Actual Following Error status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char homeOffset
Description: If this value is set to 1, the Home Offset status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char homeSwitch
Description: If this value is set to 1, the Home Switch status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char homeDone
Description: If set to 1, the Home Done will be collected. If set to 0, this data will not be collected.

Data member: unsigned char homeState
Description: If this value is set to 1, the Home State status is logged. If this value is set to 0, this status is not logged.

Part: 2/2

Data member: unsigned char inPosFlag
Description: If this value is set to 1, the In Pos status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char inPosFlag2
Description: If this value is set to 1, the In Pos 2 status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char inPosFlag3
Description: If this value is set to 1, the In Pos 3 status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char inPosFlag4
Description: If this value is set to 1, the In Pos 4 status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char inPosFlag5
Description: If this value is set to 1, the In Pos 5 status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char commandDistributionEndFlag
Description: If this value is set to 1, the Cmd Distribution End status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char posSetFlag
Description: If this value is set to 1, the Pos Set status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char delayedPosSetFlag
Description: If this value is set to 1, the Delayed Pos Set status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char positiveLS
Description: If this value is set to 1, the Positive LS status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char negativeLS
Description: If this value is set to 1, the Negative LS status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char nearPositiveLS
Description: If set to 1, the Near Positive LS will be collected. If set to 0, this data will not be collected.

Data member: unsigned char nearNegativeLS
Description: If set to 1, the Near Negative LS will be collected. If set to 0, this data will not be collected.

Data member: unsigned char externalPositiveLS
Description: If set to 1, the External Positive LS will be collected. If set to 0, this data will not be collected.

Data member: unsigned char externalNegativeLS
Description: If set to 1, the External Negative LS will be collected. If set to 0, this data will not be collected.

Data member: unsigned char positiveSoftLimit
Description: If set to 1, the Positive Soft Limit will be collected. If set to 0, this data will not be collected.

Data member: unsigned char negativeSoftLimit
Description: If set to 1, the Negative Soft Limit will be collected. If set to 0, this data will not be collected.

Data member: unsigned char opState
Description: If this value is set to 1, the Op State status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char detailOpState
Description: If this value is set to 1, the Detail Op State status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char userOffsetCommandPos
Description: If this value is set to 1, the User Offset Pos Cmd status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char userOffsetFeedbackPos
Description: If this value is set to 1, the User Offset Actual Pos status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char axisCommandMode
Description: If this value is set to 1, the Axis Command Mode status is logged. If this value is set to 0, this status is not logged.

Data member: unsigned char axisCommandModeFeedback
Description: If this value is set to 1, the Axis Command Mode Feedback status is logged. If this value is set to 0, this status is not logged.
