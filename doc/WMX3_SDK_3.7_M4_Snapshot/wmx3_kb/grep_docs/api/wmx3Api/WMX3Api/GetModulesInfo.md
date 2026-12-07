# wmx3Api::WMX3Api::GetModulesInfo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetModulesInfo
- GetModulesInfo
- wmx3Api::WMX3Api
- WMX3APIFUNC GetModulesInfo(ModulesInfoA* modules);
- WMX3Api
- WMX3APIFUNC GetModulesInfo(ModulesInfoW* modules);

## Signatures

```cpp
WMX3APIFUNC GetModulesInfo ( ModulesInfoA * modules )
```

```cpp
WMX3APIFUNC GetModulesInfo ( ModulesInfoW * modules )
```

## Overload 1

```cpp
WMX3APIFUNC GetModulesInfo ( ModulesInfoA * modules )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a32be994a302c8bdc5b7a17b64df80126

Obtain information of the modules that are loaded by the engine.

Parameters [out] modules A pointer to a ModulesInfoA object that will contain the information of the modules that are loaded by the engine.

Remarks

This function obtains the information of the modules that are loaded by the engine. The engine can execute API functions in a module library only if the corresponding module has been loaded. See ModulesInfoA for additional information
regarding the module data that can be obtained.

## Overload 2

```cpp
WMX3APIFUNC GetModulesInfo ( ModulesInfoW * modules )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a20960f081728ca407f7e820a5bb6b18a

Obtain information of the modules that are loaded by the engine.

Parameters [out] modules A pointer to a ModulesInfoW object that will contain the information of the modules that are loaded by the engine.

Remarks

This function is a variation of GetModulesInfo that obtains certain module information as wchar_t strings instead of char strings. Use this function when using Unicode character sets.
