# wmx3Api::Profile::SetupJerkLimitedSCurve

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Profile

Aliases:
- wmx3Api::Profile::SetupJerkLimitedSCurve
- SetupJerkLimitedSCurve
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupJerkLimitedSCurve (double velocity , double acc , double dec , double jerkAcc , double jerkDec , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupJerkLimitedSCurve (double velocity , double acc , double dec , double jerkAcc , double jerkDec , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a4f77724da234f87e0b2298a85b711637

Function that returns an object of this class with the parameters that are used by the JerkLimitedSCurve profile set as specified by the function arguments.
