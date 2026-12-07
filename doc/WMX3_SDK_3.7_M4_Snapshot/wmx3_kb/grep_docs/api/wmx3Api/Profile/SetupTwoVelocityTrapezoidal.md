# wmx3Api::Profile::SetupTwoVelocityTrapezoidal

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupTwoVelocityTrapezoidal
- SetupTwoVelocityTrapezoidal
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupTwoVelocityTrapezoidal (double velocity , double acc , double dec , double secondVelocity , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupTwoVelocityTrapezoidal (double velocity , double acc , double dec , double secondVelocity , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#af39b7172b5dfe0c146629c7d3f4b84cf

Function that returns an object of this class with the parameters that are used by the TwoVelocityTrapezoidal profile set as specified by the function arguments.
