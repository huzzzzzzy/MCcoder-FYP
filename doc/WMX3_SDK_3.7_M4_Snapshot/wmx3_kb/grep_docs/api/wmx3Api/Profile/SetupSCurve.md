# wmx3Api::Profile::SetupSCurve

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupSCurve
- SetupSCurve
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupSCurve (double velocity , double acc , double dec , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupSCurve (double velocity , double acc , double dec , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#aa6004d985a0bd4017e707b56474468ba

Function that returns an object of this class with the parameters that are used by the SCurve profile set as specified by the function arguments.
