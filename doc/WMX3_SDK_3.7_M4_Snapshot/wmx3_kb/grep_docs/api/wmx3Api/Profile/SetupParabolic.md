# wmx3Api::Profile::SetupParabolic

Reference edition: sdk37-compat-r2
Target SDK: 3.7 project environment
Compatibility status: inherited_unverified
Base manual: 3.6u1


Kind: method family
Owner: wmx3Api::Profile
Manual version: 3.6u1

Aliases:
- wmx3Api::Profile::SetupParabolic
- SetupParabolic
- wmx3Api::Profile
- Profile

## Signatures

```cpp
static Profile __stdcall SetupParabolic (double velocity , double acc , double dec , double startingVelocity =0, double endVelocity =0)
```

## Documentation

```cpp
static Profile __stdcall SetupParabolic (double velocity , double acc , double dec , double startingVelocity =0, double endVelocity =0)
```

Source: classwmx3_api_1_1_profile.html#a2cadc47f46e1756111086b86d5e69401

Function that returns an object of this class with the parameters that are used by the Parabolic profile set as specified by the function arguments.
