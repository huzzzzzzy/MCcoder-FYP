# wmx3Api::WMX3Api::GetWatchdog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetWatchdog
- GetWatchdog
- WMX3APIFUNC GetWatchdog(unsigned int* watchdog, unsigned int* watchdogCount = NULL);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC GetWatchdog ( unsigned int * watchdog , unsigned int * watchdogCount = NULL )
```

## Documentation

```cpp
WMX3APIFUNC GetWatchdog ( unsigned int * watchdog , unsigned int * watchdogCount = NULL )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a4512183cfce7afbaa21e1d5400044ff1

Get the watchdog time out period and the current watchdog count.

Parameters [out] watchdog The watchdog time out period set for this device, in milliseconds. If this value is 0, the device has no watchdog. [out] watchdogCount An optional argument that will retrieve the current watchdog count for this
device. This is the number of milliseconds that have elapsed since the watchdog thread last reported that the device is operating normally.

Remarks

This function obtains the current watchdog time out period and watchdog count of the device that called this function.
