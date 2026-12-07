# wmx3Api::Profile::SetupJerkLimited

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupJerkLimited
- SetupJerkLimited
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupJerkLimited (double velocity , double acc , double dec , double jerkAcc , double jerkDec , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupJerkLimited (double velocity , double acc , double dec , double jerkAcc , double jerkDec , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a0a5a23bca10961e256cc1a383257dd3a

Function that returns an object of this class with the parameters that are used by the JerkLimited profile set as specified by the function arguments.
