# wmx3Api::DetailLogBufferStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::DetailLogBufferStatus
- DetailLogBufferStatus
- opened
- samplesToCollect
- samplesCollected
- millisecondsToCollect
- millisecondsCollected

Source pages:
- classwmx3_api_1_1_detail_log_buffer_status.html
- classwmx3_api_1_1_detail_log_buffer_status.html

Qualified members:
- wmx3Api::DetailLogBufferStatus::opened :: unsigned char opened
- wmx3Api::DetailLogBufferStatus::samplesToCollect :: unsigned int samplesToCollect
- wmx3Api::DetailLogBufferStatus::samplesCollected :: unsigned int samplesCollected
- wmx3Api::DetailLogBufferStatus::millisecondsToCollect :: double millisecondsToCollect
- wmx3Api::DetailLogBufferStatus::millisecondsCollected :: double millisecondsCollected

## Overview

This class contains the status of a log buffer.

## Data members

Data member: unsigned char opened
Description: If 1, the memory for the log buffer has been allocated. If 0, no memory has been allocated for the log buffer.

Data member: unsigned int samplesToCollect
Description: The total number of samples to be collected during the logging operation. [samples].

Data member: unsigned int samplesCollected
Description: The number of samples that have been collected in the logging operation. [samples].

Data member: double millisecondsToCollect
Description: The total amount of time to collect samples during the logging operation. [ms].

Data member: double millisecondsCollected
Description: The amount of time that samples have been collected in the logging operation. [ms].
