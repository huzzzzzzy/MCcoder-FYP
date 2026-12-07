# wmx3Api::DeviceStatistics

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: type
Owner: wmx3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::DeviceStatistics
- DeviceStatistics
- DevieceStatistics
- sysFailedCount
- apiSuccessCount
- apiFailedCount
- curApiTime
- avgApiTime
- minApiTime
- maxApiTime
- sumApiTime
- rtCount
- curRtTime
- avgRtTime
- minRtTime
- maxRtTime
- sumRtTime
- curFuncProcTime
- avgFuncProcTime
- minFuncProcTime
- maxFuncProcTime
- sumFuncProcTime

Source pages:
- classwmx3_api_1_1_device_statistics.html
- classwmx3_api_1_1_device_statistics.html

Qualified members:
- wmx3Api::DeviceStatistics::sysFailedCount :: unsigned int sysFailedCount
- wmx3Api::DeviceStatistics::apiSuccessCount :: unsigned int apiSuccessCount
- wmx3Api::DeviceStatistics::apiFailedCount :: unsigned int apiFailedCount
- wmx3Api::DeviceStatistics::curApiTime :: unsigned int curApiTime
- wmx3Api::DeviceStatistics::avgApiTime :: unsigned int avgApiTime
- wmx3Api::DeviceStatistics::minApiTime :: unsigned int minApiTime
- wmx3Api::DeviceStatistics::maxApiTime :: unsigned int maxApiTime
- wmx3Api::DeviceStatistics::sumApiTime :: LARGE_INTEGER sumApiTime
- wmx3Api::DeviceStatistics::rtCount :: unsigned int rtCount
- wmx3Api::DeviceStatistics::curRtTime :: unsigned int curRtTime
- wmx3Api::DeviceStatistics::avgRtTime :: unsigned int avgRtTime
- wmx3Api::DeviceStatistics::minRtTime :: unsigned int minRtTime
- wmx3Api::DeviceStatistics::maxRtTime :: unsigned int maxRtTime
- wmx3Api::DeviceStatistics::sumRtTime :: LARGE_INTEGER sumRtTime
- wmx3Api::DeviceStatistics::curFuncProcTime :: unsigned int curFuncProcTime
- wmx3Api::DeviceStatistics::avgFuncProcTime :: unsigned int avgFuncProcTime
- wmx3Api::DeviceStatistics::minFuncProcTime :: unsigned int minFuncProcTime
- wmx3Api::DeviceStatistics::maxFuncProcTime :: unsigned int maxFuncProcTime
- wmx3Api::DeviceStatistics::sumFuncProcTime :: LARGE_INTEGER sumFuncProcTime

## Overview

This class contains device statistics data.

## Data members

Data member: unsigned int sysFailedCount
Description: The count of API calls from this device that failed because of a system error.

Data member: unsigned int apiSuccessCount
Description: The count of API calls from this device which returned no error.

Data member: unsigned int apiFailedCount
Description: The count of API calls from this device which returned an error.

Data member: unsigned int curApiTime
Description: The execution time (regardless of error or no error) of the last API call from this device, measured from the calling thread. The units are 100ns.

Data member: unsigned int avgApiTime
Description: The average execution time (regardless of of error or no error) of API calls from this device, measured from the calling thread. The units are 100ns.

Data member: unsigned int minApiTime
Description: The minimum execution time (regardless of of error or no error) of API calls from this device, measured from the calling thread. The units are 100ns.

Data member: unsigned int maxApiTime
Description: The maximum execution time (regardless of of error or no error) of API calls from this device, measured from the calling thread. The units are 100ns.

Data member: LARGE_INTEGER sumApiTime
Description: The total execution time (regardless of of error or no error) of API calls from this device, measured from the calling thread. The units are 100ns.

Data member: unsigned int rtCount
Description: The count of API calls received by the IM.

Data member: unsigned int curRtTime
Description: The time taken for the engine to return a response for the last API call from this device. The units are 100ns.

Data member: unsigned int avgRtTime
Description: The average time taken for the engine to return a response for API calls from this device. The units are 100ns.

Data member: unsigned int minRtTime
Description: The minimum time taken for the engine to return a response for API calls from this device. The units are 100ns.

Data member: unsigned int maxRtTime
Description: The maximum time taken for the engine to return a response for API calls from this device. The units are 100ns.

Data member: LARGE_INTEGER sumRtTime
Description: The total time taken for the engine to return a response for API calls from this device. The units are 100ns.

Data member: unsigned int curFuncProcTime
Description: The time taken for the engine to process the command of the last API call from this device. The units are 100ns.

Data member: unsigned int avgFuncProcTime
Description: The average time taken for the engine to process the commands of API calls from this device. The units are 100ns.

Data member: unsigned int minFuncProcTime
Description: The minimum time taken for the engine to process the commands of API calls from this device. The units are 100ns.

Data member: unsigned int maxFuncProcTime
Description: The maximum time taken for the engine to process the commands of API calls from this device. The units are 100ns.

Data member: LARGE_INTEGER sumFuncProcTime
Description: The total time taken for the engine to process the commands of API calls from this device. The units are 100ns.
