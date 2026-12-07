# wmx3Api::LogStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::LogStatus
- LogStatus
- bufferOpened
- logState
- samplesToCollect
- samplesCollected
- samplesWritten
- millisecondsToCollect
- millisecondsCollected
- millisecondsWritten

Source pages:
- classwmx3_api_1_1_log_status.html
- classwmx3_api_1_1_log_status.html

Qualified members:
- wmx3Api::LogStatus::bufferOpened :: bool bufferOpened
- wmx3Api::LogStatus::logState :: LogState::T logState
- wmx3Api::LogStatus::samplesToCollect :: unsigned int samplesToCollect
- wmx3Api::LogStatus::samplesCollected :: unsigned int samplesCollected
- wmx3Api::LogStatus::samplesWritten :: unsigned int samplesWritten
- wmx3Api::LogStatus::millisecondsToCollect :: double millisecondsToCollect
- wmx3Api::LogStatus::millisecondsCollected :: double millisecondsCollected
- wmx3Api::LogStatus::millisecondsWritten :: double millisecondsWritten

## Overview

This class contains the status of a data logging operation. Also see Log Statuses .

## Data members

Data member: bool bufferOpened
Description: If TRUE, the log buffer for this channel is opened. If FALSE, the log buffer for this channel is not opened.

Data member: LogState::T logState
Description: The state of the data logging operation.

Data member: unsigned int samplesToCollect
Description: The total number of samples to be collected during the logging operation. [samples].

Data member: unsigned int samplesCollected
Description: The number of samples that have been collected in the logging operation. [samples].

Data member: unsigned int samplesWritten
Description: The number of samples written to the log file in the logging operation. [samples].

Data member: double millisecondsToCollect
Description: The total amount of time to collect samples during the logging operation. [ms].

Data member: double millisecondsCollected
Description: The amount of time that samples have been collected in the logging operation. [ms].

Data member: double millisecondsWritten
Description: The amount of time that samples have been written to the log file in the logging operation. [ms].
