# wmx3Api::ApiLogInfo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::ApiLogInfo
- ApiLogInfo
- majorVer
- minorVer
- revision
- devId
- moduleId
- mode
- type
- dataLen
- logId
- timestamp

Source pages:
- classwmx3_api_1_1_api_log_info.html
- classwmx3_api_1_1_api_log_info.html

Qualified members:
- wmx3Api::ApiLogInfo::majorVer :: int majorVer
- wmx3Api::ApiLogInfo::minorVer :: int minorVer
- wmx3Api::ApiLogInfo::revision :: int revision
- wmx3Api::ApiLogInfo::devId :: int devId
- wmx3Api::ApiLogInfo::moduleId :: int moduleId
- wmx3Api::ApiLogInfo::mode :: int mode
- wmx3Api::ApiLogInfo::type :: ApiLogType::T type
- wmx3Api::ApiLogInfo::dataLen :: unsigned int dataLen
- wmx3Api::ApiLogInfo::logId :: unsigned short logId
- wmx3Api::ApiLogInfo::timestamp :: long long timestamp

## Overview

This class contains API log information for the command or response of one API function call.

## Data members

Data member: int majorVer
Description: The major version of the library from which the API function is called.

Data member: int minorVer
Description: The minor version of the library from which the API function is called.

Data member: int revision
Description: The revision version of the library from which the API function is called.

Data member: int devId
Description: The device ID of the device that called the API function.

Data member: int moduleId
Description: The module ID of the module that defines the API function that is called.

Data member: int mode
Description: The mode of the API function call (normal or API buffer).

Data member: ApiLogType::T type
Description: The type of the API log.

Data member: unsigned int dataLen
Description: The length of the raw data for this API function call in bytes.

Data member: unsigned short logId
Description: An ID number that is used to match the command and response of an API function call. The command and response of the same API function call will have the same ID number.

Data member: long long timestamp
Description: The timestamp of the API function call, represented as the number of 100-ns ticks since 1 January 1601 00:00:00 UTC. This value can be converted into a string representation based on the local system time with the
TimestampToString function.
