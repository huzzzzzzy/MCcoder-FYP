# wmx3Api::Profile::SetupTwoVelocitySCurve

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupTwoVelocitySCurve
- SetupTwoVelocitySCurve
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupTwoVelocitySCurve (double velocity , double acc , double dec , double secondVelocity , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupTwoVelocitySCurve (double velocity , double acc , double dec , double secondVelocity , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a281e224b947ee227958211c8f7b75184

Function that returns an object of this class with the parameters that are used by the TwoVelocitySCurve profile set as specified by the function arguments.
