# wmx3Api::Profile::SetupTwoVelocityJerkRatio

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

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
