# wmx3Api::simuApi::Simu::SetWarning

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::simuApi::Simu

Aliases:
- wmx3Api::simuApi::Simu::SetWarning
- SetWarning
- wmx3Api::simuApi::Simu

## Signatures

```cpp
SIMUAPIFUNC SetWarning ( int axis , int warningCode )
```

## Documentation

```cpp
SIMUAPIFUNC SetWarning ( int axis , int warningCode )
```

Source: classwmx3_api_1_1simu_api_1_1_simu.html#a871875bd65bbc9c49a8190d26a91a17a

Set the warning state of a simulator axis.

Parameters [in] axis The axis to set. [in] warningCode The value of warning code. 0: no warning, others: warning with set warning code.

Remarks

The signal will be updated during the next communication cycle.
