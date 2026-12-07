# wmx3Api::Profile::SetupJerkRatioFixedVelocityT

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupJerkRatioFixedVelocityT
- SetupJerkRatioFixedVelocityT
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupJerkRatioFixedVelocityT (double velocity , double acc , double dec , double jerkAccRatio , double jerkDecRatio , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupJerkRatioFixedVelocityT (double velocity , double acc , double dec , double jerkAccRatio , double jerkDecRatio , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a92ede1a24cf20fa272ee0fbd10aae97e

Function that returns an object of this class with the parameters that are used by the JerkRatioFixedVelocityT profile set as specified by the function arguments.
