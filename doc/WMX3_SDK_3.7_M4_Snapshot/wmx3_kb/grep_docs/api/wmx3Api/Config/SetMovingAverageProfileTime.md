# wmx3Api::Config::SetMovingAverageProfileTime

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::SetMovingAverageProfileTime
- SetMovingAverageProfileTime
- WMX3APIFUNC SetMovingAverageProfileTime(int axis, double milliseconds);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC SetMovingAverageProfileTime ( int axis , double milliseconds )
```

## Documentation

```cpp
WMX3APIFUNC SetMovingAverageProfileTime ( int axis , double milliseconds )
```

Source: classwmx3_api_1_1_config.html#ac984ec187252b871888a6095f486cc93

Set the moving average profile time parameter for an axis.

This function sets the Global Moving Average Profile Time Milliseconds parameter. This parameter will have no effect unless the Enable Global Moving Average Profile Time Milliseconds parameter is set to TRUE for the axis (using a function
such as SetParam or SetMotionParam ). This parameter affects motion using the TrapezoidalMAT profile type.

Parameters [in] axis The axis to set the moving average profile time. [in] milliseconds The averaging time of the moving average filter in milliseconds.
