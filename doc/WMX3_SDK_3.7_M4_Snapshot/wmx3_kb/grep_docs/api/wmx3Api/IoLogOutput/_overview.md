# wmx3Api::IoLogOutput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::IoLogOutput
- IoLogOutput
- input
- output

Source pages:
- classwmx3_api_1_1_io_log_output.html
- classwmx3_api_1_1_io_log_output.html

Qualified members:
- wmx3Api::IoLogOutput::count :: unsigned int count
- wmx3Api::IoLogOutput::overflowFlag :: unsigned char overflowFlag

## Overview

This class contains data of the IO module that has been logged using the memory log operation. This class contains data over multiple cycles.

Inheritance diagram for IoLogOutput:

## Data members

Data member: char input [ constants::maxLogOutputDataSize ][ constants::maxLogOutputIoInputByteSize ]
Description: The I/O input data over the number of cycles in the count variable. The first dimension of the array represents the cycle, and the second dimension represents I/O input bytes. Of the elements of the first dimension of the
array, it contains the data of the number of count variable values from the top. The layout of the I/O input data is determined by the SetMemoryLog function.

Data member: char output [ constants::maxLogOutputDataSize ][ constants::maxLogOutputIoOutputByteSize ]
Description: The I/O output data over the number of cycles in the count variable. The first dimension of the array represents the cycle, and the second dimension represents I/O output bytes. Of the elements of the first dimension of the
array, it contains the data of the number of count variable values from the top. The layout of the I/O output data is determined by the SetMemoryLog function.

Data member: unsigned int count
Description: The number of cycles of data that have been logged.

Data member: unsigned char overflowFlag
Description: If set to 1, some data that have not yet been retrieved by the GetMemoryLogData function have been discarded, because the buffer memory storing the memory log data ran out of space. If set to 0, there was no overflow error.

Data member: long long cycleCounter [ constants::maxLogOutputDataSize ]
Description: The cycle counter of the cycle that the data is from. The cycle counter increments by 1 each communication cycle. The first "count" indices of this array contains logged data. The data is contained in the elements of the number
of values of the "count" variable from the top of the array.
