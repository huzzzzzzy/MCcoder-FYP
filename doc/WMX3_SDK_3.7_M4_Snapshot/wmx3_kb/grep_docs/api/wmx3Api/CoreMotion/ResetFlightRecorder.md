# wmx3Api::CoreMotion::ResetFlightRecorder

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::CoreMotion
Manual version: 3.6u1

Aliases:
- wmx3Api::CoreMotion::ResetFlightRecorder
- ResetFlightRecorder
- wmx3Api::CoreMotion
- WMX3APIFUNC ResetFlightRecorder();
- CoreMotion

## Signatures

```cpp
WMX3APIFUNC ResetFlightRecorder ( )
```

## Documentation

```cpp
WMX3APIFUNC ResetFlightRecorder ( )
```

Source: classwmx3_api_1_1_core_motion.html#a79c5c451d508f67b72c6a10ae438a270

Reset the flight recorder so that it may be triggered again.

Remarks

Once the flight recorder is triggered, it can normally not be triggered again until the engine is restarted to prevent the flight recorder file from being overwritten. When this function is called after the flight recorder has been
triggered, the flight recorder will be reset so that it may be triggered again. When the flight recorder is triggered again, the previous flight recorder file will be overwritten unless it has been moved to a different directory or the
Flight Recorder Time Stamp parameter is set to enabled.
