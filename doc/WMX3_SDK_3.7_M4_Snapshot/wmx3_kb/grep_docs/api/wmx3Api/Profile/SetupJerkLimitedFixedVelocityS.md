# wmx3Api::Profile::SetupJerkLimitedFixedVelocityS

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupJerkLimitedFixedVelocityS
- SetupJerkLimitedFixedVelocityS
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupJerkLimitedFixedVelocityS (double velocity , double acc , double dec , double jerkAcc , double jerkDec , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupJerkLimitedFixedVelocityS (double velocity , double acc , double dec , double jerkAcc , double jerkDec , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a922fcbb06909ce8e1c2784005eff02ea

Function that returns an object of this class with the parameters that are used by the JerkLimitedFixedVelocityS profile set as specified by the function arguments.
