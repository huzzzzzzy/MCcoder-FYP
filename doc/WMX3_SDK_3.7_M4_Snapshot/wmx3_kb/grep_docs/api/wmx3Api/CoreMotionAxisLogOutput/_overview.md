# wmx3Api::CoreMotionAxisLogOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionAxisLogOutput
- CoreMotionAxisLogOutput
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
- classwmx3_api_1_1_core_motion_axis_log_output.html
- classwmx3_api_1_1_core_motion_axis_log_output.html

Qualified members:
- wmx3Api::CoreMotionAxisLogOutput::servoOn :: bool servoOn
- wmx3Api::CoreMotionAxisLogOutput::servoOffline :: bool servoOffline
- wmx3Api::CoreMotionAxisLogOutput::ampAlarm :: bool ampAlarm
- wmx3Api::CoreMotionAxisLogOutput::ampAlarmCode :: int ampAlarmCode
- wmx3Api::CoreMotionAxisLogOutput::followingErrorAlarm :: bool followingErrorAlarm
- wmx3Api::CoreMotionAxisLogOutput::commandPos :: double commandPos
- wmx3Api::CoreMotionAxisLogOutput::feedbackPos :: double feedbackPos
- wmx3Api::CoreMotionAxisLogOutput::compCommandPos :: double compCommandPos
- wmx3Api::CoreMotionAxisLogOutput::compFeedbackPos :: double compFeedbackPos
- wmx3Api::CoreMotionAxisLogOutput::encoderCommandPos :: int encoderCommandPos
- wmx3Api::CoreMotionAxisLogOutput::encoderFeedbackPos :: int encoderFeedbackPos
- wmx3Api::CoreMotionAxisLogOutput::commandVelocity :: double commandVelocity
- wmx3Api::CoreMotionAxisLogOutput::feedbackVelocity :: double feedbackVelocity
- wmx3Api::CoreMotionAxisLogOutput::encoderCommandVelocity :: int encoderCommandVelocity
- wmx3Api::CoreMotionAxisLogOutput::encoderFeedbackVelocity :: int encoderFeedbackVelocity
- wmx3Api::CoreMotionAxisLogOutput::commandTrq :: double commandTrq
- wmx3Api::CoreMotionAxisLogOutput::feedbackTrq :: double feedbackTrq
- wmx3Api::CoreMotionAxisLogOutput::encoderCommandTrq :: int encoderCommandTrq
- wmx3Api::CoreMotionAxisLogOutput::encoderFeedbackTrq :: int encoderFeedbackTrq
- wmx3Api::CoreMotionAxisLogOutput::followingError :: double followingError
- wmx3Api::CoreMotionAxisLogOutput::homeOffset :: double homeOffset
- wmx3Api::CoreMotionAxisLogOutput::homeSwitch :: bool homeSwitch
- wmx3Api::CoreMotionAxisLogOutput::homeDone :: bool homeDone
- wmx3Api::CoreMotionAxisLogOutput::homeState :: int homeState
- wmx3Api::CoreMotionAxisLogOutput::inPosFlag :: bool inPosFlag
- wmx3Api::CoreMotionAxisLogOutput::inPosFlag2 :: bool inPosFlag2
- wmx3Api::CoreMotionAxisLogOutput::inPosFlag3 :: bool inPosFlag3
- wmx3Api::CoreMotionAxisLogOutput::inPosFlag4 :: bool inPosFlag4
- wmx3Api::CoreMotionAxisLogOutput::inPosFlag5 :: bool inPosFlag5
- wmx3Api::CoreMotionAxisLogOutput::commandDistributionEndFlag :: bool commandDistributionEndFlag
- wmx3Api::CoreMotionAxisLogOutput::posSetFlag :: bool posSetFlag
- wmx3Api::CoreMotionAxisLogOutput::delayedPosSetFlag :: bool delayedPosSetFlag
- wmx3Api::CoreMotionAxisLogOutput::positiveLS :: bool positiveLS
- wmx3Api::CoreMotionAxisLogOutput::negativeLS :: bool negativeLS
- wmx3Api::CoreMotionAxisLogOutput::nearPositiveLS :: bool nearPositiveLS
- wmx3Api::CoreMotionAxisLogOutput::nearNegativeLS :: bool nearNegativeLS
- wmx3Api::CoreMotionAxisLogOutput::externalPositiveLS :: bool externalPositiveLS
- wmx3Api::CoreMotionAxisLogOutput::externalNegativeLS :: bool externalNegativeLS
- wmx3Api::CoreMotionAxisLogOutput::positiveSoftLimit :: bool positiveSoftLimit
- wmx3Api::CoreMotionAxisLogOutput::negativeSoftLimit :: bool negativeSoftLimit
- wmx3Api::CoreMotionAxisLogOutput::opState :: int opState
- wmx3Api::CoreMotionAxisLogOutput::detailOpState :: int detailOpState
- wmx3Api::CoreMotionAxisLogOutput::userOffsetCommandPos :: double userOffsetCommandPos
- wmx3Api::CoreMotionAxisLogOutput::userOffsetFeedbackPos :: double userOffsetFeedbackPos
- wmx3Api::CoreMotionAxisLogOutput::axisCommandMode :: int axisCommandMode
- wmx3Api::CoreMotionAxisLogOutput::axisCommandModeFeedback :: int axisCommandModeFeedback

## Overview

This class contains data of the CoreMotion module that has been logged using the memory log operation. This class contains data for one cycle.

## Data members

Data member: bool servoOn
Description: Servo on state. See also Servo On .

Data member: bool servoOffline
Description: Servo offline state. See also Servo Offline .

Data member: bool ampAlarm
Description: The amp alarm flag. See also Amp Alarm .

Data member: int ampAlarmCode
Description: The amp alarm code. See also Amp Alarm Code .

Data member: bool followingErrorAlarm
Description: The follwing error alarm flag. See also Following Error Alarm .

Data member: double commandPos
Description: The command position. See also Pos Cmd .

Data member: double feedbackPos
Description: The feedback position. See also Actual Pos .

Data member: double compCommandPos
Description: The command position after applying compensation offsets. See also Comp Pos Cmd .

Data member: double compFeedbackPos
Description: The feedback position after applying compensation offsets. See also Comp Actual Pos .

Data member: int encoderCommandPos
Description: The integer position command sent to the servo. See also Encoder Command .

Data member: int encoderFeedbackPos
Description: The integer position feedback sent from the servo. See also Encoder Feedback .

Data member: double commandVelocity
Description: The velocity command. See also Velocity Cmd .

Data member: double feedbackVelocity
Description: The velocity feedback. See also Actual Velocity .

Data member: int encoderCommandVelocity
Description: The integer velocity command sent to the servo.

Data member: int encoderFeedbackVelocity
Description: The integer velocity feedback received from the servo.

Data member: double commandTrq
Description: The torque command. See also Torque Cmd .

Data member: double feedbackTrq
Description: The torque feedback. See also Actual Torque .

Data member: int encoderCommandTrq
Description: The integer torque command sent to the servo.

Data member: int encoderFeedbackTrq
Description: The integer torque feedback received from the servo.

Data member: double followingError
Description: The following error feedback. See also Actual Following Error .

Data member: double homeOffset
Description: The home offset. See also Home Offset .

Data member: bool homeSwitch
Description: The home switch status. See also Home Switch .

Data member: bool homeDone
Description: The home done flag. See also Home Done .

Data member: int homeState
Description: The home state status. See also Home State .

Data member: bool inPosFlag
Description: The inPosFlag status. See also In Pos .

Data member: bool inPosFlag2
Description: The inPosFlag2 status. See also In Pos 2 .

Data member: bool inPosFlag3
Description: The inPosFlag3 status. See also In Pos 3 .

Data member: bool inPosFlag4
Description: The inPosFlag4 status. See also In Pos 4 .

Data member: bool inPosFlag5
Description: The inPosFlag5 status. See also In Pos 5 .

Data member: bool commandDistributionEndFlag
Description: The commandDistributionEndFlag status. See also Cmd Distribution End .

Data member: bool posSetFlag
Description: The posSetFlag status. See also Pos Set .

Data member: bool delayedPosSetFlag
Description: The delayedPosSetFlag status. See also Delayed Pos Set .

Data member: bool positiveLS
Description: The positive limit switch. See also Positive LS .

Data member: bool negativeLS
Description: The negative limit switch. See also Negative LS .

Data member: bool nearPositiveLS
Description: The near positive limit switch. See also Near Positive LS .

Data member: bool nearNegativeLS
Description: The near negative limit switch. See also Near Negative LS .

Data member: bool externalPositiveLS
Description: The external positive limit switch. See also External Positive LS .

Data member: bool externalNegativeLS
Description: The external negative limit switch. See also External Negative LS .

Data member: bool positiveSoftLimit
Description: The software positive limit switch. See also Positive Soft Limit .

Data member: bool negativeSoftLimit
Description: The software negative limit switch. See also Negative Soft Limit .

Data member: int opState
Description: The operation state of the axis. See also Op State .

Data member: int detailOpState
Description: The detailed operation state of the axis. See also Detail Op State .

Data member: double userOffsetCommandPos
Description: The command position after applying the user offset. See also User Offset Pos Cmd .

Data member: double userOffsetFeedbackPos
Description: The feedback position after applying the user offset. See also User Offset Actual Pos .

Data member: int axisCommandMode
Description: The axis command mode sent to the servo. See also Axis Command Mode .

Data member: int axisCommandModeFeedback
Description: The axis command mode feedback received from the servo. See also Axis Command Mode Feedback .
