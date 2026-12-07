# wmx3Api::WMX3Api::AutoQuitWithoutActiveDev

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::WMX3Api

Aliases:
- wmx3Api::WMX3Api::AutoQuitWithoutActiveDev
- AutoQuitWithoutActiveDev
- WMX3APIFUNC AutoQuitWithoutActiveDev(bool quit);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC AutoQuitWithoutActiveDev ( bool quit )
```

## Documentation

```cpp
WMX3APIFUNC AutoQuitWithoutActiveDev ( bool quit )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a614db13a707c0dee7d5f19f1a8be37c5

Configure the engine to automatically quit or not automatically quit when the last device is closed by a watchdog time out.

Parameters [in] quit A flag signifying whether to automatically stop the engine when the last device is closed. If set to TRUE, the engine will automatically stop. If set to FALSE, the engine will not automatically stop.

Remarks

This function configures the engine to automatically quit or not automatically quit when the last device is closed by a watchdog time out.

By default, the engine is configured to automatically quit when the last device is closed by a watchdog time out.

See also SetWatchdog
