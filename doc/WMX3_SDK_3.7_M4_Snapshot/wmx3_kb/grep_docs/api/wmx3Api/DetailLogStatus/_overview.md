# wmx3Api::DetailLogStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::DetailLogStatus
- DetailLogStatus
- state
- buffer
- interruptPeriod
- logFileCount
- samplesWrittenSize
- samplesWritten
- millisecondsWritten

Source pages:
- classwmx3_api_1_1_detail_log_status.html
- classwmx3_api_1_1_detail_log_status.html

Qualified members:
- wmx3Api::DetailLogStatus::state :: DetailLogState::T state
- wmx3Api::DetailLogStatus::buffer :: DetailLogBufferStatus buffer
- wmx3Api::DetailLogStatus::interruptPeriod :: double interruptPeriod
- wmx3Api::DetailLogStatus::logFileCount :: unsigned int logFileCount
- wmx3Api::DetailLogStatus::samplesWrittenSize :: unsigned int samplesWrittenSize
- wmx3Api::DetailLogStatus::samplesWritten :: unsigned int samplesWritten
- wmx3Api::DetailLogStatus::millisecondsWritten :: double millisecondsWritten

## Overview

This class contains the status of a data logging operation. Compared to LogStatus , there are several additional statuses. Also see Log Statuses .

## Data members

Data member: DetailLogState::T state
Description: The state of the data logging operation.

Data member: DetailLogBufferStatus buffer
Description: Statuses related to the log buffer.

Data member: double interruptPeriod
Description: The period of the interrupt (cyclic handler) that processes this log channel. [ms].

Data member: unsigned int logFileCount
Description: The file number of the log file that is written by the log operation, starting at 0 for the first file.

Data member: unsigned int samplesWrittenSize
Description: The total number of bytes in the strings written to the log file during the logging operation. [byte].

Data member: unsigned int samplesWritten
Description: The number of samples written to the log file in the logging operation. [samples].

Data member: double millisecondsWritten
Description: The amount of time that samples have been written to the log file in the logging operation. [ms].
