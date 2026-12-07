# wmx3Api::Profile::SetupJerkLimitedFixedVelocityT

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Profile

Aliases:
- wmx3Api::Profile::SetupJerkLimitedFixedVelocityT
- SetupJerkLimitedFixedVelocityT
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupJerkLimitedFixedVelocityT (double velocity , double acc , double dec , double jerkAcc , double jerkDec , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupJerkLimitedFixedVelocityT (double velocity , double acc , double dec , double jerkAcc , double jerkDec , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a489ab4a9010aaefe236f897a522181b0

Function that returns an object of this class with the parameters that are used by the JerkLimitedFixedVelocityT profile set as specified by the function arguments.
