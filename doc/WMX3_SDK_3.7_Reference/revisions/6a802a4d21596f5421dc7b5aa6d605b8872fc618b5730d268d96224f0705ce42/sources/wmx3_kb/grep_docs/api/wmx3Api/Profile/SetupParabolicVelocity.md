# wmx3Api::Profile::SetupParabolicVelocity

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Profile

Aliases:
- wmx3Api::Profile::SetupParabolicVelocity
- SetupParabolicVelocity
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupParabolicVelocity (double jerkAccRatio , double jerkDecRatio , double accTimeMilliseconds , double decTimeMilliseconds , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupParabolicVelocity (double jerkAccRatio , double jerkDecRatio , double accTimeMilliseconds , double decTimeMilliseconds , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a1d57823ab5a30820eb250af942dbd46e

Function that returns an object of this class with the parameters that are used by the ParabolicVelocity profile set as specified by the function arguments.
