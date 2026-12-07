# wmx3Api::ecApi::EcMasterStatisticsInfo::processTimeRatio

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::EcMasterStatisticsInfo
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcMasterStatisticsInfo::processTimeRatio
- processTimeRatio
- wmx3Api::ecApi::EcMasterStatisticsInfo

## Signatures

```cpp
double processTimeRatio[6]
```

## Documentation

```cpp
double processTimeRatio[6]
```

Source: classwmx3_api_1_1ec_api_1_1_ec_master_statistics_info.html#a13610557e0b1a80b3b99f12bf1914a68

Statistics of ratio of motion module process time to nominal cycle time.

Each index corresponds to the following buckets:

0: < 20% 1: 20% ~ 40% 2: 40% ~ 60% 3: 60% ~ 80% 4: 80% ~ 100% 5: > 100%

The distribution is normalized so the sum of the values in all indices is 1.

See interruptIntervalRatio for a figure illustrating the motion module process time within a communication cycle.
