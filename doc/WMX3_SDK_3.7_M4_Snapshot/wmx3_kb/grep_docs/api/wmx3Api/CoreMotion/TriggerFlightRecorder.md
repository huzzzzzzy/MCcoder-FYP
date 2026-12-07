# wmx3Api::CoreMotion::TriggerFlightRecorder

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CoreMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotion::TriggerFlightRecorder
- TriggerFlightRecorder
- wmx3Api::CoreMotion
- WMX3APIFUNC TriggerFlightRecorder();
- CoreMotion

## Signatures

```cpp
WMX3APIFUNC TriggerFlightRecorder ( )
```

## Documentation

```cpp
WMX3APIFUNC TriggerFlightRecorder ( )
```

Source: classwmx3_api_1_1_core_motion.html#afaf5bef1e270844d539f5981ce915583

Trigger the flight recorder to write the flight recorder data to file.

Remarks

This function will immediately trigger the flight recorder to write the flight recorder data to file, regardless of the flight recorder conditions specified in FlightRecorderParam .
