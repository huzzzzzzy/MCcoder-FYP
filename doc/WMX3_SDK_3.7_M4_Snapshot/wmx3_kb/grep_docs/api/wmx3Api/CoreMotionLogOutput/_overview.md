# wmx3Api::CoreMotionLogOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotionLogOutput
- CoreMotionLogOutput
- axisData

Source pages:
- classwmx3_api_1_1_core_motion_log_output.html
- classwmx3_api_1_1_core_motion_log_output.html

Qualified members:
- wmx3Api::CoreMotionLogOutput::count :: unsigned int count
- wmx3Api::CoreMotionLogOutput::overflowFlag :: unsigned char overflowFlag

## Overview

This class contains data of the CoreMotion module that has been logged using the memory log operation. This class contains data over multiple cycles.

Inheritance diagram for CoreMotionLogOutput:

## Data members

Data member: CoreMotionAxisLogOutput axisData [ constants::maxLogOutputDataSize ][ constants::maxAxes ]
Description: The log data over the number of cycles in the count variable. The first dimension of the array represents the cycle, and the second dimension represents the axis. The first dimension of the array contains the data for the
number of values contained in the variable count from the top. The second dimension of the array contains the data for the number of values specified in the variable axisCount of CoreMotionLogInput::axisSelection from the top, in the order
specified in the array axis of CoreMotionLogInput::axisSelection . When CoreMotionLogOutput is specified as an argument to GetMemoryLogData , GetMemoryLogData assigns 0 for numeric values and false for boolean values to the member variables
of this class that are not specified in SetMemoryLog .

Data member: unsigned int count
Description: The number of cycles of data that have been logged.

Data member: unsigned char overflowFlag
Description: If set to 1, some data that have not yet been retrieved by the GetMemoryLogData function have been discarded, because the buffer memory storing the memory log data ran out of space. If set to 0, there was no overflow error.

Data member: long long cycleCounter [ constants::maxLogOutputDataSize ]
Description: The cycle counter of the cycle that the data is from. The cycle counter increments by 1 each communication cycle. The first "count" indices of this array contains logged data. The data is contained in the elements of the number
of values of the "count" variable from the top of the array.
