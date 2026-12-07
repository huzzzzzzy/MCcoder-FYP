# wmx3Api::ApiBufferWatch

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiBufferWatch
- ApiBufferWatch
- enableWatch
- watchAxes
- enableWatchTriggerRoutine
- watchTriggerRoutineChannel

Source pages:
- classwmx3_api_1_1_api_buffer_watch.html
- classwmx3_api_1_1_api_buffer_watch.html

Qualified members:
- wmx3Api::ApiBufferWatch::enableWatch :: bool enableWatch
- wmx3Api::ApiBufferWatch::watchAxes :: AxisSelection watchAxes
- wmx3Api::ApiBufferWatch::enableWatchTriggerRoutine :: bool enableWatchTriggerRoutine
- wmx3Api::ApiBufferWatch::watchTriggerRoutineChannel :: int watchTriggerRoutineChannel

## Overview

This class contains watch options for an API buffer channel.

## Data members

Data member: bool enableWatch
Description: If this value is TRUE, the watch function will be enabled for this API buffer channel. If any of the axes specified in the watchAxes member of this class is in the servo off, offline, amp alarm, or limit switch triggered state,
the execution of the API buffer will stop. If this value is FALSE, the watch function is disabled.

Data member: AxisSelection watchAxes
Description: This value is used to specify any number of axes to watch for errors. This value has no effect if the enableWatch member of this class is set to FALSE.

Data member: bool enableWatchTriggerRoutine
Description: If this value is TRUE, the API buffer channel specified in the watchTriggerRoutineChannel member of this class is executed when a watch error occurs in this channel. This is used to execute error handling routines such as
stopping all axes or generating an emergency stop. This value has no effect if the enableWatch member of this class is set to FALSE.

Data member: int watchTriggerRoutineChannel
Description: This value is used to specify the API buffer channel containing the watch trigger routine. The specified API buffer channel is executed when a watch error occurs in this channel. This value has no effect if the
enableWatchTriggerRoutine member of this class is set to FALSE.
