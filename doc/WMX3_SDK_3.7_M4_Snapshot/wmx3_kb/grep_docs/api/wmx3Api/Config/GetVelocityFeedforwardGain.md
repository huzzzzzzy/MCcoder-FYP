# wmx3Api::Config::GetVelocityFeedforwardGain

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Config
Manual version: 3.6u1

Aliases:
- wmx3Api::Config::GetVelocityFeedforwardGain
- GetVelocityFeedforwardGain
- WMX3APIFUNC GetVelocityFeedforwardGain(int axis, double *pGain);
- wmx3Api::Config
- Config

## Signatures

```cpp
WMX3APIFUNC GetVelocityFeedforwardGain ( int axis , double * pGain )
```

## Documentation

```cpp
WMX3APIFUNC GetVelocityFeedforwardGain ( int axis , double * pGain )
```

Source: classwmx3_api_1_1_config.html#ae1110fcd5f561c6107c29de4d9c408b9

Get the velocity feedforward gain of an axis.

This function gets the Velocity Feedforward Gain parameter.

Parameters [in] axis The axis to get the velocity feedforward gain. [out] pGain A pointer to a double variable that will contain the velocity feedforward gain.
