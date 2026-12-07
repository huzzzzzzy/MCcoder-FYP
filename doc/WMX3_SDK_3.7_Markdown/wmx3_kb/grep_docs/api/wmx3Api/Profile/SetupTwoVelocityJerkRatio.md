# wmx3Api::Profile::SetupTwoVelocityJerkRatio

SDK version: 3.7

Reference edition: sdk37-r3
Target SDK: 3.7 project environment


Kind: method family
Owner: wmx3Api::Profile

Aliases:
- wmx3Api::Profile::SetupTwoVelocityJerkRatio
- SetupTwoVelocityJerkRatio
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupTwoVelocityJerkRatio (double velocity , double acc , double dec , double jerkAccRatio , double jerkDecRatio , double secondVelocity , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupTwoVelocityJerkRatio (double velocity , double acc , double dec , double jerkAccRatio , double jerkDecRatio , double secondVelocity , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#ace0f2f96ac9ab6d888bf17c3d72e6510

Function that returns an object of this class with the parameters that are used by the TwoVelocityJerkRatio profile set as specified by the function arguments.
