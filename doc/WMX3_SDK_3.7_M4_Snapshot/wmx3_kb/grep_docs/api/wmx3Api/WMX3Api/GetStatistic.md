# wmx3Api::WMX3Api::GetStatistic

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetStatistic
- GetStatistic
- WMX3APIFUNC GetStatistic(DeviceStatistics* statistics);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC GetStatistic ( DeviceStatistics * statistics )
```

## Documentation

```cpp
WMX3APIFUNC GetStatistic ( DeviceStatistics * statistics )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a005d4fecb537b3aef8590cb991c27112

Read the currently collected API execution statistics data.

Parameters [out] statistics A pointer to a DeviceStatistics object that will contain the collected statistics data.

Remarks

This function obtains the currently collected API execution statistics data for a device. The device must be first configured to collect this data using the SetStatistic function.

This data is collected as API functions are executed through this device. The GetStatistic function can be used to read the collected data. See the DeviceStatistics class for additional information regarding the data that is collected.

This data is not collected for API functions that are not executed by API process threads. See Function Calls for Special Processing for a list of these functions.

This data is collected for API functions when they are appended to the API buffer but not when they are executed from the API buffer (see API Buffer ).

See also SetStatistic
