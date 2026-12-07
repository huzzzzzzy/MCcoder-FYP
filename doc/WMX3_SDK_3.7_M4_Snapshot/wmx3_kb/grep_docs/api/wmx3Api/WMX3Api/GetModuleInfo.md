# wmx3Api::WMX3Api::GetModuleInfo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::WMX3Api
Manual version: 3.6u1

Aliases:
- wmx3Api::WMX3Api::GetModuleInfo
- GetModuleInfo
- wmx3Api::WMX3Api
- WMX3APIFUNC GetModuleInfo(int moduleId, ModuleInfoA* module);
- WMX3Api
- WMX3APIFUNC GetModuleInfo(int moduleId, ModuleInfoW* module);

## Signatures

```cpp
WMX3APIFUNC GetModuleInfo ( int moduleId , ModuleInfoA * module )
```

```cpp
WMX3APIFUNC GetModuleInfo ( int moduleId , ModuleInfoW * module )
```

## Overload 1

```cpp
WMX3APIFUNC GetModuleInfo ( int moduleId , ModuleInfoA * module )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#af3e38f1b3509f9765d71f97f9a67ebf5

Obtain information of a single module that is loaded by the engine.

Parameters [out] moduleId The unique id number of the module to check. [out] module A pointer to a ModuleInfoA object that will contain the information of the specified module, if it is loaded by the engine.

Remarks

This function obtains the information of a single module that is loaded by the engine.

If the module with the specified moduleId is not loaded, a ModuleIsNotLoaded error is returned.

## Overload 2

```cpp
WMX3APIFUNC GetModuleInfo ( int moduleId , ModuleInfoW * module )
```

Source: classwmx3_api_1_1_w_m_x3_api.html#a05b7ee3441f7194ccb5030a8f4004858

Obtain information of a single module that is loaded by the engine.

Parameters [out] moduleId The unique id number of the module to check. [out] module A pointer to a ModuleInfoW object that will contain the information of the specified module, if it is loaded by the engine.

Remarks

This function is a variation of GetModuleInfo that obtains certain module information as wchar_t strings instead of char strings. Use this function when using Unicode character sets.
