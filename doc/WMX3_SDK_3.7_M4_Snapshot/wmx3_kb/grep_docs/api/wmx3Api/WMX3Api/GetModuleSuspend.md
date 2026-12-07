# wmx3Api::WMX3Api::GetModuleSuspend

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetModuleSuspend
- GetModuleSuspend
- WMX3APIFUNC GetModuleSuspend(ModuleSuspend* suspend);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC GetModuleSuspend ( ModuleSuspend * suspend )
```

## Documentation

```cpp
WMX3APIFUNC GetModuleSuspend ( ModuleSuspend * suspend )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#adcfb9ebe6d9588a0fb8c7c55d235be29

Get the settings of whether to suspend loading specific platform modules when starting communication.

Parameters [out] suspend A pointer to a ModuleSuspend object that will contain the suspend setting for each platform module.

Remarks

This function reads the suspend setting of each platform module.

Suspend settings are checked by the engine whenever communication is started. Platform modules for which the suspend setting is 1 will not be loaded.
