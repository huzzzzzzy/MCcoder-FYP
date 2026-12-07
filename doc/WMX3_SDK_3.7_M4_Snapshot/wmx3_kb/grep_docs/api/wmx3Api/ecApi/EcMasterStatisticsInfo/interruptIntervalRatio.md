# wmx3Api::ecApi::EcMasterStatisticsInfo::interruptIntervalRatio

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::ecApi::EcMasterStatisticsInfo
Manual version: 3.6u1

Aliases:
- wmx3Api::ecApi::EcMasterStatisticsInfo::interruptIntervalRatio
- interruptIntervalRatio
- wmx3Api::ecApi::EcMasterStatisticsInfo

## Signatures

```cpp
double interruptIntervalRatio[9]
```

## Documentation

```cpp
double interruptIntervalRatio[9]
```

Source: classwmx3_api_1_1ec_api_1_1_ec_master_statistics_info.html#af02cc8a9d5ced370ca96b57137bd1def

Statistics of ratio of interrupt interval to nominal cycle time.

Each index corresponds to the following buckets:

0: < 20% 1: 20% ~ 50% 2: 50% ~ 80% 3: 80% ~ 95% 4: 95% ~ 105% 5: 105% ~ 120% 6: 120% ~ 150% 7: 150% ~ 180% 8: > 180%

The distribution is normalized so the sum of the values in all indices is 1.

The nominal cycle time is the specified cycle time for the master (1ms, 0.5ms, etc.).

The interrupt interval, cycle process time, motion module process time, command process time, feedback process time, and communicate process time for each communication cycle are illustrated in the following figure.
