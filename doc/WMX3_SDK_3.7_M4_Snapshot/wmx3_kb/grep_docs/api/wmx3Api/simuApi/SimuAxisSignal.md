# wmx3Api::simuApi::SimuAxisSignal

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::simuApi
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::SimuAxisSignal
- SimuAxisSignal
- servoOnFeedbackFlag
- servoOnFeedback
- ampAlarmFlag
- ampAlarm
- ampWarningFlag
- ampWarning
- ampHsFlg
- ampHs
- ampLSPFlag
- ampLSP
- ampLSNFlag
- ampLSN
- zPulse0DetectedFlag
- zPulse0Detected
- zPulse1DetectedFlag
- zPulse1Detected
- touchProbe0DetectedFlag
- touchProbe0Detected
- touchProbe1DetectedFlag
- touchProbe1Detected
- alarmCode
- warningCode
- latchedZPulse0Feedback
- latchedZPulse1Feedback
- latchedTouchProbe0Feedback
- latchedTouchProbe1Feedback

Source pages:
- classwmx3_api_1_1simu_api_1_1_simu_axis_signal.html
- classwmx3_api_1_1simu_api_1_1_simu_axis_signal.html

Qualified members:
- wmx3Api::simuApi::SimuAxisSignal::servoOnFeedbackFlag :: unsigned char servoOnFeedbackFlag
- wmx3Api::simuApi::SimuAxisSignal::servoOnFeedback :: unsigned char servoOnFeedback
- wmx3Api::simuApi::SimuAxisSignal::ampAlarmFlag :: unsigned char ampAlarmFlag
- wmx3Api::simuApi::SimuAxisSignal::ampAlarm :: unsigned char ampAlarm
- wmx3Api::simuApi::SimuAxisSignal::ampWarningFlag :: unsigned char ampWarningFlag
- wmx3Api::simuApi::SimuAxisSignal::ampWarning :: unsigned char ampWarning
- wmx3Api::simuApi::SimuAxisSignal::ampHsFlg :: unsigned char ampHsFlg
- wmx3Api::simuApi::SimuAxisSignal::ampHs :: unsigned char ampHs
- wmx3Api::simuApi::SimuAxisSignal::ampLSPFlag :: unsigned char ampLSPFlag
- wmx3Api::simuApi::SimuAxisSignal::ampLSP :: unsigned char ampLSP
- wmx3Api::simuApi::SimuAxisSignal::ampLSNFlag :: unsigned char ampLSNFlag
- wmx3Api::simuApi::SimuAxisSignal::ampLSN :: unsigned char ampLSN
- wmx3Api::simuApi::SimuAxisSignal::zPulse0DetectedFlag :: unsigned char zPulse0DetectedFlag
- wmx3Api::simuApi::SimuAxisSignal::zPulse0Detected :: unsigned char zPulse0Detected
- wmx3Api::simuApi::SimuAxisSignal::zPulse1DetectedFlag :: unsigned char zPulse1DetectedFlag
- wmx3Api::simuApi::SimuAxisSignal::zPulse1Detected :: unsigned char zPulse1Detected
- wmx3Api::simuApi::SimuAxisSignal::touchProbe0DetectedFlag :: unsigned char touchProbe0DetectedFlag
- wmx3Api::simuApi::SimuAxisSignal::touchProbe0Detected :: unsigned char touchProbe0Detected
- wmx3Api::simuApi::SimuAxisSignal::touchProbe1DetectedFlag :: unsigned char touchProbe1DetectedFlag
- wmx3Api::simuApi::SimuAxisSignal::touchProbe1Detected :: unsigned char touchProbe1Detected
- wmx3Api::simuApi::SimuAxisSignal::alarmCode :: long alarmCode
- wmx3Api::simuApi::SimuAxisSignal::warningCode :: long warningCode
- wmx3Api::simuApi::SimuAxisSignal::latchedZPulse0Feedback :: long latchedZPulse0Feedback
- wmx3Api::simuApi::SimuAxisSignal::latchedZPulse1Feedback :: long latchedZPulse1Feedback
- wmx3Api::simuApi::SimuAxisSignal::latchedTouchProbe0Feedback :: long latchedTouchProbe0Feedback
- wmx3Api::simuApi::SimuAxisSignal::latchedTouchProbe1Feedback :: long latchedTouchProbe1Feedback

## Overview

This class describes the simulator axis signal.

## Data members

Data member: unsigned char servoOnFeedbackFlag
Description: 1 if the value of servoOnFeedback is set and 0 otherwise.

Data member: unsigned char servoOnFeedback
Description: 1 if servo is on and 0 otherwise.

Data member: unsigned char ampAlarmFlag
Description: 1 if the value of ampAlarm is set and 0 otherwise.

Data member: unsigned char ampAlarm
Description: 1 if amp is in alarm state and 0 otherwise.

Data member: unsigned char ampWarningFlag
Description: 1 if the value of ampWarning is set and 0 otherwise.

Data member: unsigned char ampWarning
Description: 1 if amp is in warning state and 0 otherwise.

Data member: unsigned char ampHsFlg
Description: 1 if the value of ampHs is set and 0 otherwise.

Data member: unsigned char ampHs
Description: 1 if home switch is on and 0 otherwise.

Data member: unsigned char ampLSPFlag
Description: 1 if the value of ampLSP is set and 0 otherwise.

Data member: unsigned char ampLSP
Description: 1 if positive limit sensor is on and 0 otherwise.

Data member: unsigned char ampLSNFlag
Description: 1 if the value of ampLSN is set and 0 otherwise.

Data member: unsigned char ampLSN
Description: 1 if negative limit sensor is on and 0 otherwise.

Data member: unsigned char zPulse0DetectedFlag
Description: 1 if the value of zPulse0Detected is set and 0 otherwise.

Data member: unsigned char zPulse0Detected
Description: 1 if ZPulse 0 detected signal is on and 0 otherwise.

Data member: unsigned char zPulse1DetectedFlag
Description: 1 if the value of zPulse1Detected is set and 0 otherwise.

Data member: unsigned char zPulse1Detected
Description: 1 if ZPulse 1 detected signal is on and 0 otherwise.

Data member: unsigned char touchProbe0DetectedFlag
Description: 1 if the value of touchProbe0Detected is set and 0 otherwise.

Data member: unsigned char touchProbe0Detected
Description: 1 if touch probe 0 detected signal is on and 0 otherwise.

Data member: unsigned char touchProbe1DetectedFlag
Description: 1 if the value of touchProbe1Detected is set and 0 otherwise.

Data member: unsigned char touchProbe1Detected
Description: 1 if touch probe 1 detected signal is on and 0 otherwise.

Data member: long alarmCode
Description: The value of the alarm code.

Data member: long warningCode
Description: The value of the warning code.

Data member: long latchedZPulse0Feedback
Description: The value of the latched ZPulse 0 feedback.

Data member: long latchedZPulse1Feedback
Description: The value of the latched ZPulse 1 feedback.

Data member: long latchedTouchProbe0Feedback
Description: The value of the latched touch probe 0 feedback.

Data member: long latchedTouchProbe1Feedback
Description: The value of the latched touch probe 1 feedback.
