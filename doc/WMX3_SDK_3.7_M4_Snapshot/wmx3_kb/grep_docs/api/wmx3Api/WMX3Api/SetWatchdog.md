# wmx3Api::WMX3Api::SetWatchdog

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::SetWatchdog
- SetWatchdog
- wmx3Api::WMX3Api
- WMX3APIFUNC SetWatchdog(unsigned int watchdog);
- WMX3Api
- WMX3APIFUNC SetWatchdog(int deviceId, unsigned int watchdog);

## Signatures

```cpp
WMX3APIFUNC SetWatchdog ( unsigned int watchdog )
```

```cpp
WMX3APIFUNC SetWatchdog ( int deviceId , unsigned int watchdog )
```

## Overload 1

```cpp
WMX3APIFUNC SetWatchdog ( int deviceId , unsigned int watchdog )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#ada0659ffbec24711f4ecfcda35aaacc8

Set the watchdog time out period for a specific device.

Parameters [in] watchdog The watchdog time out period, in milliseconds. [in] deviceId The device ID of the device.

Remarks

This function sets the watchdog time out period for the device with the specified ID.

See also Overview

## Overload 2

```cpp
WMX3APIFUNC SetWatchdog ( unsigned int watchdog )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#ac189b7eb45eb8308211043d06295edfd

Set the watchdog time out period for the device that called this function.

Parameters [in] watchdog The watchdog time out period, in milliseconds.

Remarks

This function sets the watchdog time out period for the device that called this function. Even if this function is not called, a watchdog timer is enabled for each device using the default time out period. If the process that created the
device is closed without closing the device, the device will be automatically closed after the watchdog time out period elapses.

See also Overview
