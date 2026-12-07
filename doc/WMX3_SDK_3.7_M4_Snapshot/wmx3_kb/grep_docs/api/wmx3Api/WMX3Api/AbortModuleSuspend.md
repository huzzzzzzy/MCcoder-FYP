# wmx3Api::WMX3Api::AbortModuleSuspend

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::AbortModuleSuspend
- AbortModuleSuspend
- WMX3APIFUNC AbortModuleSuspend();
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC AbortModuleSuspend ( )
```

## Documentation

```cpp
WMX3APIFUNC AbortModuleSuspend ( )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a810fd37c50c63ecf7fa02f11efabd90c

Clear all settings of whether to suspend loading specific platform modules when starting communication.

Remarks

This function clears all suspend settings that have been set by SetModuleSuspend .

All platform modules that are enabled in the configuration file will be loaded by the engine the next time communication is started.
