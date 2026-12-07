# wmx3Api::LogOptions

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::LogOptions
- LogOptions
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
- inPosFlag
- inPosFlag2
- inPosFlag3
- inPosFlag4
- inPosFlag5
- commandDistributionEndFlag
- posSetFlag
- delayedPosSetFlag
- opState
- detailOpState
- userOffsetCommandPos
- userOffsetFeedbackPos
- axisCommandMode
- axisCommandModeFeedback
- followingErrorAlarm
- ampAlarm
- ampAlarmCode
- servoOn
- servoOffline
- positiveLS
- negativeLS
- nearPositiveLS
- nearNegativeLS
- externalPositiveLS
- externalNegativeLS
- positiveSoftLimit
- negativeSoftLimit
- homeState
- homeSwitch
- homeDone
- triggerOnCommandChange
- triggerOnEvent
- triggerEventID

Source pages:
- classwmx3_api_1_1_log_options.html
- classwmx3_api_1_1_log_options.html
- classwmx3_api_1_1_log_options.html

Qualified members:
- wmx3Api::LogOptions::commandPos :: unsigned char commandPos
- wmx3Api::LogOptions::feedbackPos :: unsigned char feedbackPos
- wmx3Api::LogOptions::compCommandPos :: unsigned char compCommandPos
- wmx3Api::LogOptions::compFeedbackPos :: unsigned char compFeedbackPos
- wmx3Api::LogOptions::encoderCommandPos :: unsigned char encoderCommandPos
- wmx3Api::LogOptions::encoderFeedbackPos :: unsigned char encoderFeedbackPos
- wmx3Api::LogOptions::commandVelocity :: unsigned char commandVelocity
- wmx3Api::LogOptions::feedbackVelocity :: unsigned char feedbackVelocity
- wmx3Api::LogOptions::encoderCommandVelocity :: unsigned char encoderCommandVelocity
- wmx3Api::LogOptions::encoderFeedbackVelocity :: unsigned char encoderFeedbackVelocity
- wmx3Api::LogOptions::commandTrq :: unsigned char commandTrq
- wmx3Api::LogOptions::feedbackTrq :: unsigned char feedbackTrq
- wmx3Api::LogOptions::encoderCommandTrq :: unsigned char encoderCommandTrq
- wmx3Api::LogOptions::encoderFeedbackTrq :: unsigned char encoderFeedbackTrq
- wmx3Api::LogOptions::followingError :: unsigned char followingError
- wmx3Api::LogOptions::homeOffset :: unsigned char homeOffset
- wmx3Api::LogOptions::inPosFlag :: unsigned char inPosFlag
- wmx3Api::LogOptions::inPosFlag2 :: unsigned char inPosFlag2
- wmx3Api::LogOptions::inPosFlag3 :: unsigned char inPosFlag3
- wmx3Api::LogOptions::inPosFlag4 :: unsigned char inPosFlag4
- wmx3Api::LogOptions::inPosFlag5 :: unsigned char inPosFlag5
- wmx3Api::LogOptions::commandDistributionEndFlag :: unsigned char commandDistributionEndFlag
- wmx3Api::LogOptions::posSetFlag :: unsigned char posSetFlag
- wmx3Api::LogOptions::delayedPosSetFlag :: unsigned char delayedPosSetFlag
- wmx3Api::LogOptions::opState :: unsigned char opState
- wmx3Api::LogOptions::detailOpState :: unsigned char detailOpState
- wmx3Api::LogOptions::userOffsetCommandPos :: unsigned char userOffsetCommandPos
- wmx3Api::LogOptions::userOffsetFeedbackPos :: unsigned char userOffsetFeedbackPos
- wmx3Api::LogOptions::axisCommandMode :: unsigned char axisCommandMode
- wmx3Api::LogOptions::axisCommandModeFeedback :: unsigned char axisCommandModeFeedback
- wmx3Api::LogOptions::followingErrorAlarm :: unsigned char followingErrorAlarm
- wmx3Api::LogOptions::ampAlarm :: unsigned char ampAlarm
- wmx3Api::LogOptions::ampAlarmCode :: unsigned char ampAlarmCode
- wmx3Api::LogOptions::servoOn :: unsigned char servoOn
- wmx3Api::LogOptions::servoOffline :: unsigned char servoOffline
- wmx3Api::LogOptions::positiveLS :: unsigned char positiveLS
- wmx3Api::LogOptions::negativeLS :: unsigned char negativeLS
- wmx3Api::LogOptions::nearPositiveLS :: unsigned char nearPositiveLS
- wmx3Api::LogOptions::nearNegativeLS :: unsigned char nearNegativeLS
- wmx3Api::LogOptions::externalPositiveLS :: unsigned char externalPositiveLS
- wmx3Api::LogOptions::externalNegativeLS :: unsigned char externalNegativeLS
- wmx3Api::LogOptions::positiveSoftLimit :: unsigned char positiveSoftLimit
- wmx3Api::LogOptions::negativeSoftLimit :: unsigned char negativeSoftLimit
- wmx3Api::LogOptions::homeState :: unsigned char homeState
- wmx3Api::LogOptions::homeSwitch :: unsigned char homeSwitch
- wmx3Api::LogOptions::homeDone :: unsigned char homeDone
- wmx3Api::LogOptions::triggerOnCommandChange :: unsigned char triggerOnCommandChange
- wmx3Api::LogOptions::triggerOnEvent :: unsigned char triggerOnEvent
- wmx3Api::LogOptions::triggerEventID :: unsigned int triggerEventID

## Overview

This class contains options that specify the data to collect during a data logging operation.

## Data members

Part: 1/2

Data member: unsigned char commandPos
Description: If set to 1, the Pos Cmd data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char feedbackPos
Description: If set to 1, the Actual Pos data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char compCommandPos
Description: If set to 1, the Comp Pos Cmd data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char compFeedbackPos
Description: If set to 1, the Comp Actual Pos data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char encoderCommandPos
Description: If set to 1, the Encoder Command data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char encoderFeedbackPos
Description: If set to 1, the Encoder Feedback data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char commandVelocity
Description: If set to 1, the Velocity Cmd data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char feedbackVelocity
Description: If set to 1, the Actual Velocity data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char encoderCommandVelocity
Description: If set to 1, the velocity command data sent to the servo will be collected. If set to 0, this data will not be collected.

Data member: unsigned char encoderFeedbackVelocity
Description: If set to 1, the velocity feedback data received from the servo will be collected. If set to 0, this data will not be collected.

Data member: unsigned char commandTrq
Description: If set to 1, the Torque Cmd data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char feedbackTrq
Description: If set to 1, the Actual Torque data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char encoderCommandTrq
Description: If set to 1, the torque command data sent to the servo will be collected. If set to 0, this data will not be collected.

Data member: unsigned char encoderFeedbackTrq
Description: If set to 1, the torque feedback data received from the servo will be collected. If set to 0, this data will not be collected.

Data member: unsigned char followingError
Description: If set to 1, the Actual Following Error data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char homeOffset
Description: If set to 1, the home offset data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char inPosFlag
Description: If set to 1, the In Pos data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char inPosFlag2
Description: If set to 1, the In Pos 2 data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char inPosFlag3
Description: If set to 1, the In Pos 3 data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char inPosFlag4
Description: If set to 1, the In Pos 4 data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char inPosFlag5
Description: If set to 1, the In Pos 5 data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char commandDistributionEndFlag
Description: If set to 1, the Cmd Distribution End status data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char posSetFlag
Description: If set to 1, the Pos Set status data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char delayedPosSetFlag
Description: If set to 1, the Delayed Pos Set status data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char opState
Description: If set to 1, the Op State status data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char detailOpState
Description: If set to 1, the Detail Op State status data will be collected. If set to 0, this data will not be collected.

Part: 2/2

Data member: unsigned char userOffsetCommandPos
Description: If set to 1, the User Offset Pos Cmd status data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char userOffsetFeedbackPos
Description: If set to 1, the User Offset Actual Pos status data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char axisCommandMode
Description: If set to 1, the Axis Command Mode status data will be collected. If set to 0, this data will not be collected.

Data member: unsigned char axisCommandModeFeedback
Description: If set to 1, the command mode of the axis returned by the servo is logged. This is the command mode that the servo is actually operating in compared to the requested command mode that is returned by the Axis Command Mode
status. If set to 0, this data will not be collected.

Data member: unsigned char followingErrorAlarm
Description: If set to 1, the Following Error Alarm will be collected. If set to 0, this data will not be collected.

Data member: unsigned char ampAlarm
Description: If set to 1, the Amp Alarm will be collected. If set to 0, this data will not be collected.

Data member: unsigned char ampAlarmCode
Description: If set to 1, the Amp Alarm Code will be collected. If set to 0, this data will not be collected.

Data member: unsigned char servoOn
Description: If set to 1, the Servo On will be collected. If set to 0, this data will not be collected.

Data member: unsigned char servoOffline
Description: If set to 1, the Servo Offline will be collected. If set to 0, this data will not be collected.

Data member: unsigned char positiveLS
Description: If set to 1, the Positive LS will be collected. If set to 0, this data will not be collected.

Data member: unsigned char negativeLS
Description: If set to 1, the Negative LS will be collected. If set to 0, this data will not be collected.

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

Data member: unsigned char homeState
Description: If set to 1, the Home State will be collected. If set to 0, this data will not be collected.

Data member: unsigned char homeSwitch
Description: If set to 1, the Home Switch will be collected. If set to 0, this data will not be collected.

Data member: unsigned char homeDone
Description: If set to 1, the Home Done will be collected. If set to 0, this data will not be collected.

Data member: unsigned char triggerOnCommandChange
Description: If set to 0, data logging will begin when the StartLog function is called. If set to 1, data logging will not immediately begin after the StartLog function is called. Instead, data logging will begin the next time the command
of one of the logged axes changes. Position command mode axes will start data logging when the command position changes, Velocity command mode axes will start data logging when the command velocity changes, and Torque command mode axes will
start data logging when the command torque changes.

Data member: unsigned char triggerOnEvent
Description: If set to 0, data logging will begin when the StartLog function is called. If set to 1, data logging will not immediately begin after the StartLog function is called. Instead, data logging will begin the next time that the
condition of the event specified by the triggerEventID becomes true.

Data member: unsigned int triggerEventID
Description: When triggerOnEvent is set to 1, this value specifies the ID of the event to trigger data logging.
