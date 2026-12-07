# wmx3Api::Profile::SetupJerkRatioFixedVelocityS

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Profile

Aliases:
- wmx3Api::Profile::SetupJerkRatioFixedVelocityS
- SetupJerkRatioFixedVelocityS
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupJerkRatioFixedVelocityS (double velocity , double acc , double dec , double jerkAccRatio , double jerkDecRatio , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupJerkRatioFixedVelocityS (double velocity , double acc , double dec , double jerkAccRatio , double jerkDecRatio , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#ac222dc600a231bd240dd329aad256693

Function that returns an object of this class with the parameters that are used by the JerkRatioFixedVelocityS profile set as specified by the function arguments.
