# wmx3Api::simuApi::Simu::SetUpdatePeriod

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::simuApi::Simu
Manual version: 3.6u1

Aliases:
- wmx3Api::simuApi::Simu::SetUpdatePeriod
- SetUpdatePeriod
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetUpdatePeriod ( unsigned int period )
```

## Documentation

```cpp
SIMUAPIFUNC SetUpdatePeriod ( unsigned int period )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#ad67aa6351d543c34b01ac1ce25fd6221

Set the master info update period.

Parameters [in] period New master info update period in unit ms.

Remarks

The default update period is 1ms. If the master info does not need to be updated so often, system resource use can be reduced by specifying a larger period to reduce the update frequency.
