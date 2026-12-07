# wmx3Api::simuApi::Simu::GetMasterInfo

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::GetMasterInfo
- GetMasterInfo
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC GetMasterInfo ( SimuMasterInfo * masterInfo )
```

## Documentation

```cpp
SIMUAPIFUNC GetMasterInfo ( SimuMasterInfo * masterInfo )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#ae9afb0646e4ea14eeb7060536fa83410

Read the current master information from the engine.

Parameters [out] masterInfo A pointer to a SimuMasterInfo class that will be filled in with the current master information.
