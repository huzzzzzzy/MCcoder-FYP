# wmx3Api::WMX3Api::ResetWatchdogTimer

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::ResetWatchdogTimer
- ResetWatchdogTimer
- WMX3APIFUNC ResetWatchdogTimer();
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC ResetWatchdogTimer ( )
```

## Documentation

```cpp
WMX3APIFUNC ResetWatchdogTimer ( )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a796ca4d81cca4348d6daf7bc57634cbe

Reset the watchdog count of a device.

Remarks

This function resets the watchdog count value of the device that called this function so that it is considered to be alive until the watchdog time out period elapses again. Normally, this function does not need to be called, as the watchdog
thread that is automatically started when a device is created will periodically reset the watchdog count.
