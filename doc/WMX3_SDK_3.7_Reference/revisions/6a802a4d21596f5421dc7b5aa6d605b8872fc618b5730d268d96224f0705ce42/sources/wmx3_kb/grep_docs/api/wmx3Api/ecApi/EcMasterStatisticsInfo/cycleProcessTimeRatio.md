# wmx3Api::ecApi::EcMasterStatisticsInfo::cycleProcessTimeRatio

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::ecApi::EcMasterStatisticsInfo

Aliases:
- wmx3Api::ecApi::EcMasterStatisticsInfo::cycleProcessTimeRatio
- cycleProcessTimeRatio
- wmx3Api::ecApi::EcMasterStatisticsInfo

## Signatures

```cpp
double cycleProcessTimeRatio[6]
```

## Documentation

```cpp
double cycleProcessTimeRatio[6]
```

Source: classwmx3_api_1_1ec_api_1_1_ec_master_statistics_info.html#a74426b95bbd8e74b06f1c49229252f98

Statistics of ratio of cycle process time to nominal cycle time.

Each index corresponds to the following buckets:

0: < 20% 1: 20% ~ 40% 2: 40% ~ 60% 3: 60% ~ 80% 4: 80% ~ 100% 5: > 100%

The distribution is normalized so the sum of the values in all indices is 1.

See interruptIntervalRatio for a figure illustrating the cycle process time within a communication cycle.
