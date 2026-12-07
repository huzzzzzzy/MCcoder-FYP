# wmx3Api::LogApiLogInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::LogApiLogInput
- LogApiLogInput
- CycleCounter
- Time
- type

Source pages:
- classwmx3_api_1_1_log_api_log_input.html
- classwmx3_api_1_1_log_api_log_input.html
- classwmx3_api_1_1_log_api_log_input.html

Qualified members:
- wmx3Api::LogApiLogInput::type :: LogInputType type

Enum values:
- wmx3Api::LogApiLogInput::CycleCounter
- wmx3Api::LogApiLogInput::Time

## Overview

This class specifies the log data to be collected by the Log module.

Inheritance diagram for LogApiLogInput:

## Data members

Data member: LogInputType type
Description: The type of log data to collect.

## Enumerator documentation

Enumerator: wmx3Api::LogApiLogInput::CycleCounter
Description: Collect the cycle counter data. This is the number of communication cycles that have elapsed since communication was started.

Enumerator: wmx3Api::LogApiLogInput::Time
Description: Collect the time data. This is the amount of time that has elapsed since the engine was started. [microseconds]
