# wmx3Api::IOLogInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: revised_partial
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::IOLogInput
- IOLogInput
- inputIOAddress
- inputSize
- outputIOAddress
- outputSize
- inputIOLogFormat
- inputIOFormatCount
- outputIOLogFormat
- outputIOFormatCount

Source pages:
- classwmx3_api_1_1_io_log_input.html
- classwmx3_api_1_1_io_log_input.html

Qualified members:
- wmx3Api::IOLogInput::inputSize :: unsigned int inputSize
- wmx3Api::IOLogInput::outputSize :: unsigned int outputSize
- wmx3Api::IOLogInput::inputIOFormatCount :: unsigned int inputIOFormatCount
- wmx3Api::IOLogInput::outputIOFormatCount :: unsigned int outputIOFormatCount

## Overview

This class specifies the log data to be collected by the IO module.

Inheritance diagram for IOLogInput:

## Data members

Data member: IOAddress inputIOAddress [ constants::maxIoLogAddressSize ]
Description: An array with each index specifying one or more bits of contiguous input data of the I/O space. The byte and bit members specify the starting address, and the size member specifies the number of bits to log from the starting
address. The input data to be logged are specified in the first inputSize indices of this array. If the same input bit is specified in more than one index of this array, the input bit will appear only once in the log file. Input bits will
appear in the log file in ascending order of their address, regardless of the order that the input bit was specified in this array.

Data member: unsigned int inputSize
Description: Specifies the indices of the inputIOAddress array that specifies input data to be logged. The maximum value that can be specified is maxIoLogAddressSize .

Data member: IOAddress outputIOAddress [ constants::maxIoLogAddressSize ]
Description: An array with each index specifying one or more bits of contiguous output data of the I/O space. The byte and bit members specify the starting address, and the size member specifies the number of bits to log from the starting
address. The output data to be logged are specified in the first outputSize indices of this array. If the same output bit is specified in more than one index of this array, the output bit will appear only once in the log file. Output bits
will appear in the log file in ascending order of their address, regardless of the order that the output bit was specified in this array.

Data member: unsigned int outputSize
Description: Specifies the indices of the outputIOAddress array that specifies output data to be logged. The maximum value that can be specified is maxIoLogAddressSize .

Data member: AIOFormat inputIOLogFormat [ constants::maxIoLogFormatSize ]
Description: An array with each index specifying a contiguous segment of the input I/O space to be logged using a specific format. The size of the segment is determined by the specified aioFormatType . The input data to be logged are
specified in the first inputIOFormatCount indices of this array.

Data member: unsigned int inputIOFormatCount
Description: Specifies the indices of the inputIOLogFormat array that specifies the input data to be logged in specific formats. The maximum value that can be specified is maxIoLogFormatSize .

Data member: AIOFormat outputIOLogFormat [ constants::maxIoLogFormatSize ]
Description: An array with each index specifying a contiguous segment of the output I/O space to be logged using a specific format. The size of the segment is determined by the specified aioFormatType . The output data to be logged are
specified in the first outputIOFormatCount indices of this array.

Data member: unsigned int outputIOFormatCount
Description: Specifies the indices of the outputIOLogFormat array that specifies the output data to be logged in specific formats. The maximum value that can be specified is maxIoLogFormatSize .

## SDK 3.7 项目用法

- [io](../../../guide/sdk37-compat/io.md)
