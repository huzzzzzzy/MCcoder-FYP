# wmx3Api::ecApi::EcMasterStatisticsInfo::communicateProcessTimeRatio

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::EcMasterStatisticsInfo
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcMasterStatisticsInfo::communicateProcessTimeRatio
- communicateProcessTimeRatio
- wmx3Api::ecApi::EcMasterStatisticsInfo

## Signatures

```cpp
double communicateProcessTimeRatio[6]
```

## Documentation

```cpp
double communicateProcessTimeRatio[6]
```

Source: classwmx3_api_1_1ec_api_1_1_ec_master_statistics_info.html#abcb04de384bcfe93197c3ac58d07d04a

Statistics of ratio of communicate process time to nominal cycle time.

Each index corresponds to the following buckets:

0: < 20% 1: 20% ~ 40% 2: 40% ~ 60% 3: 60% ~ 80% 4: 80% ~ 100% 5: > 100%

The distribution is normalized so the sum of the values in all indices is 1.

See interruptIntervalRatio for a figure illustrating the communicate process time within a communication cycle.
