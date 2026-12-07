# wmx3Api::simuApi::Simu::SetHomeSwitch

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::SetHomeSwitch
- SetHomeSwitch
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetHomeSwitch ( int axis , int newStatus )
```

## Documentation

```cpp
SIMUAPIFUNC SetHomeSwitch ( int axis , int newStatus )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a3e30ed97f2e2aa7dfc07bf218f37c430

Set the home switch state of a simulator axis.

Parameters [in] axis The axis to set. [in] newStatus The new home switch status to set. 0: home switch off, 1: home switch on.

Remarks

The signal will be updated during the next communication cycle.
