# wmx3Api::MemoryLogAxisData

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::MemoryLogAxisData
- MemoryLogAxisData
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

Source pages:
- classwmx3_api_1_1_memory_log_axis_data.html
- classwmx3_api_1_1_memory_log_axis_data.html

Qualified members:
- wmx3Api::MemoryLogAxisData::commandPos :: double commandPos
- wmx3Api::MemoryLogAxisData::feedbackPos :: double feedbackPos
- wmx3Api::MemoryLogAxisData::compCommandPos :: double compCommandPos
- wmx3Api::MemoryLogAxisData::compFeedbackPos :: double compFeedbackPos
- wmx3Api::MemoryLogAxisData::encoderCommandPos :: int encoderCommandPos
- wmx3Api::MemoryLogAxisData::encoderFeedbackPos :: int encoderFeedbackPos
- wmx3Api::MemoryLogAxisData::commandVelocity :: double commandVelocity
- wmx3Api::MemoryLogAxisData::feedbackVelocity :: double feedbackVelocity
- wmx3Api::MemoryLogAxisData::encoderCommandVelocity :: int encoderCommandVelocity
- wmx3Api::MemoryLogAxisData::encoderFeedbackVelocity :: int encoderFeedbackVelocity
- wmx3Api::MemoryLogAxisData::commandTrq :: double commandTrq
- wmx3Api::MemoryLogAxisData::feedbackTrq :: double feedbackTrq
- wmx3Api::MemoryLogAxisData::encoderCommandTrq :: int encoderCommandTrq
- wmx3Api::MemoryLogAxisData::encoderFeedbackTrq :: int encoderFeedbackTrq
- wmx3Api::MemoryLogAxisData::followingError :: double followingError
- wmx3Api::MemoryLogAxisData::homeOffset :: double homeOffset
- wmx3Api::MemoryLogAxisData::inPosFlag :: unsigned char inPosFlag
- wmx3Api::MemoryLogAxisData::inPosFlag2 :: unsigned char inPosFlag2
- wmx3Api::MemoryLogAxisData::inPosFlag3 :: unsigned char inPosFlag3
- wmx3Api::MemoryLogAxisData::inPosFlag4 :: unsigned char inPosFlag4
- wmx3Api::MemoryLogAxisData::inPosFlag5 :: unsigned char inPosFlag5
- wmx3Api::MemoryLogAxisData::commandDistributionEndFlag :: unsigned char commandDistributionEndFlag
- wmx3Api::MemoryLogAxisData::posSetFlag :: unsigned char posSetFlag
- wmx3Api::MemoryLogAxisData::delayedPosSetFlag :: unsigned char delayedPosSetFlag
- wmx3Api::MemoryLogAxisData::opState :: int opState
- wmx3Api::MemoryLogAxisData::detailOpState :: int detailOpState
- wmx3Api::MemoryLogAxisData::userOffsetCommandPos :: double userOffsetCommandPos
- wmx3Api::MemoryLogAxisData::userOffsetFeedbackPos :: double userOffsetFeedbackPos
- wmx3Api::MemoryLogAxisData::axisCommandMode :: int axisCommandMode
- wmx3Api::MemoryLogAxisData::axisCommandModeFeedback :: int axisCommandModeFeedback

## Overview

This class contains axis data that has been recorded by a memory log operation.

## Data members

Data member: double commandPos
Description: The command position.

Data member: double feedbackPos
Description: The feedback position.

Data member: double compCommandPos
Description: The command position after applying compensation offsets.

Data member: double compFeedbackPos
Description: The feedback position after applying compensation offsets.

Data member: int encoderCommandPos
Description: The integer position command sent to the servo.

Data member: int encoderFeedbackPos
Description: The integer position feedback sent from the servo.

Data member: double commandVelocity
Description: The velocity command.

Data member: double feedbackVelocity
Description: The velocity feedback.

Data member: int encoderCommandVelocity
Description: The integer velocity command sent to the servo.

Data member: int encoderFeedbackVelocity
Description: The integer velocity feedback received from the servo.

Data member: double commandTrq
Description: The torque command.

Data member: double feedbackTrq
Description: The torque feedback.

Data member: int encoderCommandTrq
Description: The integer torque command sent to the servo.

Data member: int encoderFeedbackTrq
Description: The integer torque feedback received from the servo.

Data member: double followingError
Description: The following error feedback.

Data member: double homeOffset
Description: The home offset.

Data member: unsigned char inPosFlag
Description: The inPosFlag status.

Data member: unsigned char inPosFlag2
Description: The inPosFlag2 status.

Data member: unsigned char inPosFlag3
Description: The inPosFlag3 status.

Data member: unsigned char inPosFlag4
Description: The inPosFlag4 status.

Data member: unsigned char inPosFlag5
Description: The inPosFlag5 status.

Data member: unsigned char commandDistributionEndFlag
Description: The commandDistributionEndFlag status.

Data member: unsigned char posSetFlag
Description: The posSetFlag status.

Data member: unsigned char delayedPosSetFlag
Description: The delayedPosSetFlag status.

Data member: int opState
Description: The opState status.

Data member: int detailOpState
Description: The detailOpState status.

Data member: double userOffsetCommandPos
Description: The command position after applying the user offset.

Data member: double userOffsetFeedbackPos
Description: The feedback position after applying the user offset.

Data member: int axisCommandMode
Description: The axis command mode sent to the servo.

Data member: int axisCommandModeFeedback
Description: The axis command mode feedback received from the servo.
