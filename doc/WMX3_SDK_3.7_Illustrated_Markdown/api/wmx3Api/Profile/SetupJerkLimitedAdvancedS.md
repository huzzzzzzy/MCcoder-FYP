# wmx3Api::Profile::SetupJerkLimitedAdvancedS

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Profile

Aliases:
- wmx3Api::Profile::SetupJerkLimitedAdvancedS
- SetupJerkLimitedAdvancedS
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupJerkLimitedAdvancedS (double velocity , double acc , double dec , double jerkAcc , double jerkDec , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupJerkLimitedAdvancedS (double velocity , double acc , double dec , double jerkAcc , double jerkDec , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#aa838d0b5e8cf4c80eb8d0ad41d30a230

Function that returns an object of this class with the parameters that are used by the JerkLimitedAdvancedS profile set as specified by the function arguments.
