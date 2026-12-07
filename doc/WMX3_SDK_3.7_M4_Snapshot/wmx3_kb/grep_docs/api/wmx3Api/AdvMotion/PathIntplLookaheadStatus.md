# wmx3Api::AdvMotion::PathIntplLookaheadStatus

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api::AdvMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::AdvMotion::PathIntplLookaheadStatus
- PathIntplLookaheadStatus
- AdvMotion_PathIntplLookaheadStatus
- AdvMotion::PathIntplLookaheadStatus
- state
- remainBuffer
- freeBuffer
- executedBuffer
- maxBuffer
- remainCommandCount
- executedCommandCount
- totalCommandCount
- lastOverrideTimeMilliseconds
- lastOverridePointsPerMillisecond

Source pages:
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_status.html
- classwmx3_api_1_1_adv_motion_1_1_path_intpl_lookahead_status.html

Qualified members:
- wmx3Api::AdvMotion::PathIntplLookaheadStatus::state :: PathIntplLookaheadState::T state
- wmx3Api::AdvMotion::PathIntplLookaheadStatus::remainBuffer :: unsigned int remainBuffer
- wmx3Api::AdvMotion::PathIntplLookaheadStatus::freeBuffer :: unsigned int freeBuffer
- wmx3Api::AdvMotion::PathIntplLookaheadStatus::executedBuffer :: unsigned int executedBuffer
- wmx3Api::AdvMotion::PathIntplLookaheadStatus::maxBuffer :: unsigned int maxBuffer
- wmx3Api::AdvMotion::PathIntplLookaheadStatus::remainCommandCount :: unsigned int remainCommandCount
- wmx3Api::AdvMotion::PathIntplLookaheadStatus::executedCommandCount :: unsigned int executedCommandCount
- wmx3Api::AdvMotion::PathIntplLookaheadStatus::totalCommandCount :: unsigned int totalCommandCount
- wmx3Api::AdvMotion::PathIntplLookaheadStatus::lastOverrideTimeMilliseconds :: double lastOverrideTimeMilliseconds
- wmx3Api::AdvMotion::PathIntplLookaheadStatus::lastOverridePointsPerMillisecond :: double lastOverridePointsPerMillisecond

## Overview

This class contains status data for a path interpolation with look ahead channel.

## Data members

Data member: PathIntplLookaheadState::T state
Description: The state of the path interpolation with look ahead channel.

Data member: unsigned int remainBuffer
Description: The number of point data in the buffer that have not been executed yet. Each point data occupies one space in the buffer allocated with CreatePathIntplLookaheadBuffer . Each command that is added to the buffer with
AddPathIntplLookaheadCommand may occupy one or more buffer spaces, depending on the type of command and parameters such as sampleDistance .

Data member: unsigned int freeBuffer
Description: The number of additional point data that can be stored in the buffer memory. Buffer memory is allocated with the CreatePathIntplLookaheadBuffer function. Buffer memory is freed as the path interpolation with look ahead channel
executes commands.

Data member: unsigned int executedBuffer
Description: The number of point data that have been executed by the path interpolation with look ahead channel. As additional point data may be added to the buffer as it executes, this value may become greater than the size of the buffer
memory. This value is cleared when the ClearPathIntplLookahead function is called.

Data member: unsigned int maxBuffer
Description: The total size of the buffer memory for storing point data, in units of points. This value is equal to the amount specified to the CreatePathIntplLookaheadBuffer function. The number of bytes of memory that each point occupies
can be obtained with the GetPathIntplLookaheadBytesPerPoint function.

Data member: unsigned int remainCommandCount
Description: The number of commands remaining in the path. Commands are added to the path interpolation with the AddPathIntplLookaheadCommand function. Each command may occupy one or more point data spaces in the buffer. This value only
decreases when a command completes. For linear and circular interpolation commands, this value decreases when the axes reach the target position. For sleep commands, this value decreases after the sleep time elapses.

Data member: unsigned int executedCommandCount
Description: The number of commands that have been executed. This value only increases when a command completes. For linear and circular interpolation commands, this value increases when the axes reach the target position. For sleep
commands, this value increases after the sleep time elapses.

Data member: unsigned int totalCommandCount
Description: The total number of commands that have been added to the path. This value is equal to remainCommandCount plus executedCommandCount . This value is cleared when the ClearPathIntplLookahead function is called.

Data member: double lastOverrideTimeMilliseconds
Description: The number of milliseconds taken to calculate the look ahead velocity and acceleration profiles the last time that points were appended to the path while in motion. This status can be helpful when setting the optional parameter
overrideTimePointsPerMillisecond .

Data member: double lastOverridePointsPerMillisecond
Description: The number of points processed per millisecond when calculating the look ahead velocity and acceleration profiles the last time that points were appended to the path while in motion. This status can be helpful when setting the
optional parameter overrideTimePointsPerMillisecond .
