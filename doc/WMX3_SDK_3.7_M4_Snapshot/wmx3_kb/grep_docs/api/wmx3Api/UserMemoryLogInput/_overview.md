# wmx3Api::UserMemoryLogInput

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::UserMemoryLogInput
- UserMemoryLogInput
- mAddress
- mAddressSize
- mLogFormat
- mFormatCount

Source pages:
- classwmx3_api_1_1_user_memory_log_input.html
- classwmx3_api_1_1_user_memory_log_input.html

Qualified members:
- wmx3Api::UserMemoryLogInput::mAddressSize :: unsigned int mAddressSize
- wmx3Api::UserMemoryLogInput::mFormatCount :: unsigned int mFormatCount

## Overview

This class specifies the log data to be collected by the UserMemory module.

Inheritance diagram for UserMemoryLogInput:

## Data members

Data member: MAddress mAddress [ constants::maxUserMemoryLogAddressSize ]
Description: An array with each index specifying one or more contiguous bits of the user memory space. The byte and bit members specify the starting address, and the size member specifies the number of bits to log from the starting address.
The user memory data to be logged are specified in the first mAddressSize indices of this array. If the same user memory bit is specified in more than one index of this array, the user memory bit will appear only once in the log file. User
memory bits will appear in the log file in ascending order of their address, regardless of the order that the user memory bit was specified in this array.

Data member: unsigned int mAddressSize
Description: Specifies the indices of the mAddress array that specifies user memory data to be logged. The maximum value that can be specified is maxUserMemoryLogAddressSize .

Data member: AIOFormat mLogFormat [ constants::maxUserMemoryLogFormatSize ]
Description: An array with each index specifying a contiguous segment of the user memory space to be logged using a specific format. The size of the segment is determined by the specified aioFormatType . The user memory data to be logged
are specified in the first mFormatCount indices of this array.

Data member: unsigned int mFormatCount
Description: Specifies the indices of the mLogFormat array that specifies the user memory data to be logged in specific formats. The maximum value that can be specified is maxUserMemoryLogFormatSize .
