# wmx3Api::WMX3Api::SetModuleSuspend

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::SetModuleSuspend
- SetModuleSuspend
- WMX3APIFUNC SetModuleSuspend(ModuleSuspend* suspend);
- wmx3Api::WMX3Api
- WMX3Api

## Signatures

```cpp
WMX3APIFUNC SetModuleSuspend ( ModuleSuspend * suspend )
```

## Documentation

```cpp
WMX3APIFUNC SetModuleSuspend ( ModuleSuspend * suspend )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#ad59599c614635523460d56ccc5738f97

Set whether to suspend loading specific platform modules when starting communication.

Parameters [in] suspend A pointer to a ModuleSuspend object that contains the suspend setting for each platform module.

Remarks

This function configures the engine to suspend loading specific platform modules when communication is started.

Platform modules for which the suspend setting is set to 1 are not loaded.

Platform modules for which the suspend setting is set to 0 are loaded.

One use of this function is to dynamically switch between loading the simulator module and non-simulator platform modules without stopping the engine or modifying configuration files.

The following modules may be suspended by this function:

SimuPlatform EcPlatform RtexPlatform MIIIPlatform

Platform modules that are disabled in the configuration file will not be loaded, regardless of its suspend setting.

The applied suspend settings take effect the next time communication is started.
